"""Validate the staged SDK and atomically replace each artifact under an exclusive lock."""

import argparse
import ast
import ctypes
import errno
import fcntl
import hashlib
import json
import keyword
import os
import re
import shutil
import signal
import subprocess
import sys
from pathlib import Path

REQUIRED_PACKAGE_FILES = (
    "__init__.py",
    "client.py",
    "errors.py",
    "types.py",
    "py.typed",
    "api/__init__.py",
    "api/default/__init__.py",
    "models/__init__.py",
)

_HTTP_METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")


def _python_identifier(value: str) -> str:
    try:
        from openapi_python_client.strings import PythonIdentifier

        return str(PythonIdentifier(value, prefix="field_"))
    except ImportError:
        cleaned = re.sub(r"[^0-9A-Za-z_]", "_", value)
        parts = re.findall(r"[A-Z]+(?=[A-Z][a-z]|\b)|[A-Z]?[a-z]+|[0-9]+", cleaned)
        ident = "_".join(parts).lower() if parts else cleaned.lower()
        if keyword.iskeyword(ident):
            ident = f"{ident}_"
        if not ident or not ident.isidentifier() or ident.startswith("_"):
            ident = f"field_{ident}"
        return ident


def _extract_exported_names(tree: ast.Module) -> tuple[set[str], dict[str, str]]:
    names: set[str] = set()
    lazy_exports: dict[str, str] = {}

    def visit(stmts: list[ast.stmt]) -> None:
        for node in stmts:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(node.name)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        names.add(target.id)
                        if target.id == "_EXPORTS" and isinstance(node.value, ast.Dict):
                            for key, val in zip(node.value.keys, node.value.values):
                                if (
                                    isinstance(key, ast.Constant)
                                    and isinstance(key.value, str)
                                    and isinstance(val, ast.Constant)
                                    and isinstance(val.value, str)
                                ):
                                    lazy_exports[key.value] = val.value
                                    names.add(key.value)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                names.add(node.target.id)
                if node.target.id == "_EXPORTS" and isinstance(node.value, ast.Dict):
                    for key, val in zip(node.value.keys, node.value.values):
                        if (
                            isinstance(key, ast.Constant)
                            and isinstance(key.value, str)
                            and isinstance(val, ast.Constant)
                            and isinstance(val.value, str)
                        ):
                            lazy_exports[key.value] = val.value
                            names.add(key.value)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    names.add(alias.asname or alias.name.split(".")[0])
            elif isinstance(node, ast.If):
                visit(node.body)
                visit(node.orelse)
            elif isinstance(node, ast.Try):
                visit(node.body)
                for handler in node.handlers:
                    visit(handler.body)
                visit(node.orelse)
                visit(node.finalbody)
            elif isinstance(node, ast.With):
                visit(node.body)

    visit(tree.body)
    return names, lazy_exports


def _validate_staged_tree(project: Path, package: str, canonical_bytes: bytes) -> None:
    for name in REQUIRED_PACKAGE_FILES:
        if not (project / package / name).is_file():
            raise RuntimeError(f"Missing staged SDK file: {package}/{name}")

    setup = project / "setup.py"
    readme = project / "README.md"
    if not readme.read_bytes().strip():
        raise RuntimeError("Generated README is empty")

    ast.parse(setup.read_bytes(), filename=str(setup), feature_version=(3, 10))

    modules: dict[str, tuple[Path, ast.Module, bool]] = {}
    exported_names: dict[str, set[str]] = {}
    lazy_exports_by_mod: dict[str, dict[str, str]] = {}

    for path in sorted((project / package).rglob("*.py")):
        tree = ast.parse(path.read_bytes(), filename=str(path), feature_version=(3, 10))
        rel = path.relative_to(project)
        if rel.name == "__init__.py":
            mod_name = ".".join(rel.parts[:-1])
            is_pkg = True
        else:
            mod_name = ".".join((*rel.parts[:-1], rel.stem))
            is_pkg = False
        modules[mod_name] = (path, tree, is_pkg)
        names, lazy = _extract_exported_names(tree)
        exported_names[mod_name] = names
        if lazy:
            lazy_exports_by_mod[mod_name] = lazy

    spec = json.loads(canonical_bytes.decode("utf-8"))
    paths = spec.get("paths") or {}
    if isinstance(paths, dict):
        for path_item in paths.values():
            if not isinstance(path_item, dict):
                continue
            for method in _HTTP_METHODS:
                operation = path_item.get(method)
                if not isinstance(operation, dict):
                    continue
                op_id = operation.get("operationId")
                if not isinstance(op_id, str) or not op_id:
                    continue
                tags = operation.get("tags")
                tag = _python_identifier(tags[0]) if isinstance(tags, list) and tags else "default"
                op_mod = _python_identifier(op_id)
                init_mod = f"{package}.api.{tag}"
                target_mod = f"{init_mod}.{op_mod}"
                if init_mod not in modules:
                    raise RuntimeError(f"Missing generated API tag package: {package}/api/{tag}/__init__.py")
                if target_mod not in modules:
                    raise RuntimeError(f"Missing generated operation module: {package}/api/{tag}/{op_mod}.py")
                required_sync = {"sync", "sync_detailed"}
                required_async = {"asyncio", "asyncio_detailed"}
                responses = operation.get("responses")
                if isinstance(responses, dict) and any(
                    isinstance(resp, dict) and "text/event-stream" in (resp.get("content") or {})
                    for resp in responses.values()
                ):
                    required_sync.add("stream_sync")
                    required_async.add("stream_asyncio")
                sync_defs = {
                    node.name for node in modules[target_mod][1].body if isinstance(node, ast.FunctionDef)
                }
                async_defs = {
                    node.name for node in modules[target_mod][1].body if isinstance(node, ast.AsyncFunctionDef)
                }
                missing_funcs = sorted((required_sync - sync_defs) | (required_async - async_defs))
                if missing_funcs:
                    raise RuntimeError(
                        f"Missing generated endpoint function(s) in {package}/api/{tag}/{op_mod}.py: "
                        f"{', '.join(missing_funcs)}"
                    )

    for mod_name, lazy in lazy_exports_by_mod.items():
        for symbol, submod in lazy.items():
            target_mod = f"{mod_name}.{submod}"
            if target_mod not in modules:
                raise RuntimeError(f"Broken lazy export in {mod_name}: missing module {target_mod}")
            if symbol not in exported_names[target_mod]:
                raise RuntimeError(f"Broken lazy export in {mod_name}: {symbol!r} not found in {target_mod}")

    for mod_name, (path, tree, is_pkg) in modules.items():
        pkg_parts = mod_name.split(".") if is_pkg else mod_name.split(".")[:-1]
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if (alias.name == package or alias.name.startswith(f"{package}.")) and alias.name not in modules:
                        raise RuntimeError(f"Broken internal import in {path}: {alias.name}")
            elif isinstance(node, ast.ImportFrom):
                if node.level > 0:
                    if node.level - 1 >= len(pkg_parts):
                        raise RuntimeError(f"Relative import escapes package in {path}")
                    base_parts = pkg_parts[: len(pkg_parts) - (node.level - 1)]
                    target_parts = [*base_parts, *(node.module.split(".") if node.module else [])]
                    target_mod = ".".join(target_parts)
                elif node.module == package or (node.module or "").startswith(f"{package}."):
                    target_mod = node.module
                else:
                    continue
                if target_mod not in modules:
                    raise RuntimeError(f"Broken internal import in {path}: missing module {target_mod}")
                for alias in node.names:
                    if alias.name == "*":
                        continue
                    if (
                        f"{target_mod}.{alias.name}" not in modules
                        and alias.name not in exported_names[target_mod]
                    ):
                        raise RuntimeError(
                            f"Broken internal import in {path}: cannot import {alias.name!r} from {target_mod!r}"
                        )


def _has_git_marker(root: Path) -> bool:
    resolved = root.resolve()
    return any((directory / ".git").exists() for directory in (resolved, *resolved.parents))


def _ensure_clean_destination(root: Path, package: str, *, force: bool) -> None:
    if force:
        return
    try:
        probe = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        if not _has_git_marker(root):
            return
        raise RuntimeError(
            f"Refusing to overwrite {package}/ because git cleanliness could not be checked "
            f"(pass --force or FORCE=1 to replace): {exc}"
        ) from exc
    if probe.returncode != 0:
        if not _has_git_marker(root):
            return
        detail = probe.stderr.strip() or f"git rev-parse exited {probe.returncode}"
        raise RuntimeError(
            f"Refusing to overwrite {package}/ because git cleanliness could not be checked "
            f"(pass --force or FORCE=1 to replace): {detail}"
        )
    toplevel = Path(probe.stdout.strip()).resolve()
    if toplevel != root.resolve():
        raise RuntimeError(
            f"Refusing to overwrite {package}/ because git top-level {str(toplevel)!r} "
            f"does not match {str(root.resolve())!r} (pass --force or FORCE=1 to replace)"
        )
    status = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "status",
            "--porcelain=v1",
            "--untracked-files=all",
            "--",
            package,
            "setup.py",
            "GENERATED_CLIENT.md",
        ],
        capture_output=True,
        text=True,
    )
    if status.returncode != 0:
        detail = status.stderr.strip() or f"git status exited {status.returncode}"
        raise RuntimeError(
            f"Refusing to overwrite {package}/ because git status failed "
            f"(pass --force or FORCE=1 to replace): {detail}"
        )
    if status.stdout.strip():
        raise RuntimeError(
            f"Refusing to overwrite dirty or untracked generated files under {package}/ "
            f"(pass --force or FORCE=1 to replace):\n{status.stdout.rstrip()}"
        )


def _swap_directories(source: Path, destination: Path) -> None:
    libc = ctypes.CDLL(None, use_errno=True)
    source_bytes = os.fsencode(source)
    destination_bytes = os.fsencode(destination)
    if sys.platform == "darwin":
        rename = libc.renamex_np
        rename.argtypes = (ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint)
        result = rename(source_bytes, destination_bytes, 0x00000002)  # RENAME_SWAP
    elif sys.platform.startswith("linux") and hasattr(libc, "renameat2"):
        rename = libc.renameat2
        rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
        at_fdcwd = -100
        result = rename(at_fdcwd, source_bytes, at_fdcwd, destination_bytes, 2)  # RENAME_EXCHANGE
    else:
        raise OSError(errno.ENOSYS, "Atomic directory swap is unavailable", str(destination))
    if result != 0:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), str(source), None, str(destination))


def publish(stage: Path, package: str, root: Path, *, force: bool = False) -> None:
    project = stage / "project"
    canonical_staged = (stage / "canonical-openapi.json").read_bytes()
    _validate_staged_tree(project, package, canonical_staged)
    setup = project / "setup.py"
    readme = project / "README.md"

    # Keep the lock file in place so concurrent regenerations lock the same inode.
    with (root / ".sdk-generation.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        canonical = (root / "openapi.json").read_bytes()
        if canonical_staged != canonical:
            raise RuntimeError("Staged canonical OpenAPI snapshot differs from current openapi.json")
        expected = (root / ".busbar-openapi-sha256").read_text().strip()
        if hashlib.sha256(canonical).hexdigest() != expected:
            raise RuntimeError("openapi.json SHA-256 does not match .busbar-openapi-sha256")
        _ensure_clean_destination(root, package, force=force)
        _replace_artifacts(stage, package, root, project, setup, readme)


def _replace_artifacts(stage: Path, package: str, root: Path, project: Path, setup: Path, readme: Path) -> None:
    artifacts = ((project / package, package), (setup, "setup.py"), (readme, "GENERATED_CLIENT.md"))
    backup = stage / "backup"
    backup.mkdir()
    attempted = []
    recovery = stage / "recovery-needed"
    recovery.touch()
    try:
        for source, name in artifacts:
            destination = root / name
            exists = destination.exists() or destination.is_symlink()
            if exists and name == package:
                # Record the staged identity before the syscall, including if a
                # signal interrupts Python immediately after the swap.
                attempted.append((source, destination, None, source.stat()))
                _swap_directories(source, destination)
            else:
                original = None
                if exists:
                    original = backup / name
                    shutil.copy2(destination, original, follow_symlinks=False)
                attempted.append((source, destination, original, None))
                # A first install needs only a plain rename, even on filesystems
                # that reject the directory exchange flags with ENOSYS or EINVAL.
                os.replace(source, destination)
    except BaseException:
        for source, destination, original, staged_stat in reversed(attempted):
            if staged_stat is not None:
                try:
                    destination_stat = destination.lstat()
                except FileNotFoundError:
                    continue
                if not os.path.samestat(destination_stat, staged_stat):
                    continue
                _swap_directories(source, destination)
            elif not source.exists():
                if original is None:
                    os.replace(destination, source)
                else:
                    os.replace(original, destination)
        recovery.unlink()
        raise
    else:
        recovery.unlink()


def _interrupt(signum, frame):
    raise InterruptedError(f"Generation interrupted by signal {signum}")


if __name__ == "__main__":
    for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, _interrupt)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("package")
    parser.add_argument("--force", action="store_true")
    cli_args = parser.parse_args()
    publish(cli_args.stage, cli_args.package, Path.cwd(), force=cli_args.force)
