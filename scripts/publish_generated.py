"""Validate the staged SDK and atomically replace each artifact under an exclusive lock."""

import ast
import ctypes
import errno
import fcntl
import hashlib
import os
import shutil
import signal
import sys
from pathlib import Path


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


def publish(stage: Path, package: str, root: Path) -> None:
    project = stage / "project"
    for name in ("__init__.py", "client.py", "types.py", "py.typed",
                 "api/default/__init__.py", "models/__init__.py"):
        if not (project / package / name).is_file():
            raise RuntimeError(f"Missing staged SDK file: {package}/{name}")

    setup = project / "setup.py"
    readme = project / "README.md"
    if not readme.read_bytes().strip():
        raise RuntimeError("Generated README is empty")
    for path in [setup, *sorted((project / package).rglob("*.py"))]:
        ast.parse(path.read_bytes(), filename=str(path), feature_version=(3, 10))

    # Keep the lock file in place so concurrent regenerations lock the same inode.
    with (root / ".sdk-generation.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        canonical = (root / "openapi.json").read_bytes()
        if (stage / "canonical-openapi.json").read_bytes() != canonical:
            raise RuntimeError("Staged canonical OpenAPI snapshot differs from current openapi.json")
        expected = (root / ".busbar-openapi-sha256").read_text().strip()
        if hashlib.sha256(canonical).hexdigest() != expected:
            raise RuntimeError("openapi.json SHA-256 does not match .busbar-openapi-sha256")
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
    publish(Path(sys.argv[1]), sys.argv[2], Path.cwd())
