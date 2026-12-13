"""Validate the staged SDK and publish it with rollback on replacement failure."""

import ast
import fcntl
import signal
import sys
from pathlib import Path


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

    artifacts = ((project / package, package), (setup, "setup.py"), (readme, "GENERATED_CLIENT.md"))
    backup = stage / "backup"
    backup.mkdir()
    attempted = []
    try:
        for source, name in artifacts:
            destination = root / name
            original = backup / name
            attempted.append((source, destination, original))
            if destination.exists() or destination.is_symlink():
                destination.replace(original)
            source.replace(destination)
    except BaseException:
        try:
            for source, destination, original in reversed(attempted):
                if not source.exists():
                    destination.replace(source)
                if original.exists() or original.is_symlink():
                    original.replace(destination)
        except BaseException:
            (stage / "recovery-needed").touch()
            raise
        raise


def _interrupt(signum, frame):
    raise InterruptedError(f"Generation interrupted by signal {signum}")


if __name__ == "__main__":
    for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, _interrupt)
    # The recipe is stable across generations and provides a lock without a new repository artifact.
    with Path("Makefile").open() as recipe:
        fcntl.flock(recipe, fcntl.LOCK_EX)
        publish(Path(sys.argv[1]), sys.argv[2], Path.cwd())
