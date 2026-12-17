import hashlib
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tests.wire_fixtures import clean_git_env

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/check-generated.sh"


class GeneratedDrift(unittest.TestCase):
    def test_generated_changes_are_rejected(self):
        env = clean_git_env()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", directory], check=True, env=env)
            package = root / "busbar_admin"
            package.mkdir()
            (package / "client.py").write_text("original\n")
            (root / "setup.py").write_text("original\n")
            (root / "GENERATED_CLIENT.md").write_text("original\n")
            spec = b"{}\n"
            (root / "openapi.json").write_bytes(spec)
            (root / ".busbar-openapi-sha256").write_text(hashlib.sha256(spec).hexdigest() + "\n")
            subprocess.run(["git", "-C", directory, "add", "."], check=True, env=env)
            subprocess.run(
                ["git", "-C", directory, "-c", "core.hooksPath=/dev/null",
                 "-c", "user.name=Test", "-c",
                 "user.email=test@example.invalid", "-c", "commit.gpgsign=true",
                 "-c", f"gpg.program={root / 'missing-gpg'}", "commit", "--no-gpg-sign", "-qm", "fixture"],
                check=True,
                env=env,
            )

            def check(expected):
                result = subprocess.run(["bash", str(SCRIPT)], cwd=root, capture_output=True, env=env)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)

            check(0)
            for path in [package / "new_wrapper.py", root / "GENERATED_CLIENT.md", root / "setup.py"]:
                with self.subTest(path=path.name):
                    original = path.read_bytes() if path.exists() else None
                    path.write_text("changed\n")
                    check(1)
                    subprocess.run(["git", "-C", directory, "add", str(path)], check=True, env=env)
                    check(1)
                    subprocess.run(["git", "-C", directory, "reset", "-q", "HEAD"], check=True, env=env)
                    if original is None:
                        path.unlink()
                    else:
                        path.write_bytes(original)
            (root / "unrelated.txt").write_text("unrelated\n")
            check(0)
            (package / "client.py").unlink()
            check(1)

    def test_committed_openapi_sha256_mismatch_is_rejected(self):
        env = clean_git_env()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", directory], check=True, env=env)
            package = root / "busbar_admin"
            package.mkdir()
            (package / "client.py").write_text("original\n")
            (root / "setup.py").write_text("original\n")
            (root / "GENERATED_CLIENT.md").write_text("original\n")
            (root / "openapi.json").write_bytes(b'{"drifted": true}\n')
            (root / ".busbar-openapi-sha256").write_text(hashlib.sha256(b"{}\n").hexdigest() + "\n")
            subprocess.run(["git", "-C", directory, "add", "."], check=True, env=env)
            subprocess.run(
                ["git", "-C", directory, "-c", "core.hooksPath=/dev/null",
                 "-c", "user.name=Test", "-c",
                 "user.email=test@example.invalid", "-c", "commit.gpgsign=true",
                 "-c", f"gpg.program={root / 'missing-gpg'}", "commit", "--no-gpg-sign", "-qm", "fixture"],
                check=True,
                env=env,
            )
            result = subprocess.run(["bash", str(SCRIPT)], cwd=root, capture_output=True, env=env)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_clean_git_env_strips_inherited_hook_variables(self):
        with patch.dict(
            os.environ,
            {
                "GIT_DIR": "/nonexistent/.git",
                "GIT_INDEX_FILE": "/nonexistent/index",
                "GIT_WORK_TREE": "/nonexistent/work",
            },
        ):
            stripped = clean_git_env()
        self.assertFalse(any(key.startswith("GIT_") for key in stripped))
