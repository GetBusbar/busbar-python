import hashlib
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tests.wire_fixtures import clean_git_env

if sys.platform == "win32":
    raise unittest.SkipTest("The generation publisher requires POSIX directory operations and locking")

import fcntl

from scripts.publish_generated import _swap_directories, publish

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = {
    "busbar_admin/__init__.py": "# original package\n",
    "setup.py": "# original setup\n",
    "GENERATED_CLIENT.md": "original readme\n",
}
PACKAGE_FILES = (
    "__init__.py",
    "client.py",
    "errors.py",
    "types.py",
    "py.typed",
    "api/__init__.py",
    "api/default/__init__.py",
    "models/__init__.py",
)


class GenerationRecipe(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for name, value in ORIGINAL.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value)
        shutil.copyfile(ROOT / "Makefile", self.root / "Makefile")
        (self.root / "scripts").mkdir(exist_ok=True)
        shutil.copyfile(ROOT / "scripts/prepare_spec.py", self.root / "scripts/prepare_spec.py")
        (self.root / "openapi.json").write_text("{}\n", encoding="utf-8")
        shutil.copyfile(ROOT / "scripts/check-openapi-sha256.sh", self.root / "scripts/check-openapi-sha256.sh")
        digest = hashlib.sha256((self.root / "openapi.json").read_bytes()).hexdigest()
        (self.root / ".busbar-openapi-sha256").write_text(digest + "\n")
        self.staging_root = self.root / "staging"
        self.staging_root.mkdir()
        env_patch = patch.dict(os.environ, clean_git_env(), clear=True)
        env_patch.start()
        self.addCleanup(env_patch.stop)

    def assert_original_sources(self):
        for name, value in ORIGINAL.items():
            self.assertEqual((self.root / name).read_text(), value)

    def make(self, generator_version, generator_body):
        binary = self.root / "recipe-python"
        binary.write_text(
            "#!/bin/sh\n"
            'if [ "$1" = "-m" ] && [ "$2" = "ruff" ]; then exit 0; fi\n'
            'if [ "$1" != "-m" ] || [ "$2" != "openapi_python_client" ]; then\n'
            f'    exec {shlex.quote(sys.executable)} "$@"\n'
            'fi\n'
            'shift 2\n'
            'if [ "$1" = "--version" ]; then\n'
            f'    echo "openapi-python-client version: {generator_version}"\n'
            "    exit 0\n"
            "fi\n"
            "touch generator-invoked\n"
            + generator_body
        )
        binary.chmod(0o755)
        return subprocess.run(
            ["make", "generate", "GENERATOR_VERSION=test-fixture", f"PYTHON={binary}"],
            cwd=self.root,
            capture_output=True,
            env=clean_git_env(),
        )

    def test_generator_version_mismatch_stops_before_generation(self):
        result = self.make("wrong-version", "exit 0\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"pinned generator", result.stderr)
        self.assertFalse((self.root / "generator-invoked").exists())
        self.assert_original_sources()

    def test_generator_failure_preserves_installed_sources(self):
        result = self.make("test-fixture", "exit 1\n")
        self.assertTrue((self.root / "generator-invoked").exists(), result.stdout + result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assert_original_sources()
        self.assertEqual(list(self.root.glob(".sdk-generation.*")), [])

    def test_compatibility_failure_preserves_installed_sources(self):
        scripts = self.root / "scripts"
        scripts.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / "scripts/generate_compatibility.py", scripts / "compatibility.py")
        (scripts / "generate_compatibility.py").write_text(
            "from pathlib import Path\n"
            "from sys import argv\n"
            "from compatibility import main\n"
            "package, spec = map(Path, argv[1:])\n"
            "assert spec.name == 'canonical-openapi.json'\n"
            "try:\n"
            "    main(package, spec)\n"
            "finally:\n"
            "    alias = package / 'api/default/delete_api_v1_admin_hooks_name.py'\n"
            "    if alias.is_file():\n"
            "        Path('first-staged-alias.py').write_bytes(alias.read_bytes())\n"
        )
        shutil.copyfile(ROOT / "openapi.json", self.root / "openapi.json")
        shutil.copyfile(ROOT / ".busbar-openapi-sha256", self.root / ".busbar-openapi-sha256")
        installed_alias = self.root / "busbar_admin/api/default/delete_api_v1_admin_hooks_name.py"
        installed_alias.parent.mkdir(parents=True)
        original_alias = b"# installed compatibility wrapper\r\n"
        installed_alias.write_bytes(original_alias)
        result = self.make("test-fixture", (
            'echo "{}" > openapi.json\n'
            'while [ "$1" != "--output-path" ]; do shift; done\n'
            'mkdir -p "$2/busbar_admin/api/default"\n'
            'touch "$2/busbar_admin/api/default/delete_hooks_name.py"\n'
            'echo "# new setup" > "$2/setup.py"\n'
            'echo "new readme" > "$2/README.md"\n'
        ))
        self.assertNotEqual(result.returncode, 0)
        # The missing target follows delete_hooks_name, whose wrapper was already written.
        self.assertIn(b"Missing generated compatibility target: delete_keys_id", result.stderr)
        self.assertIn(b"from .delete_hooks_name import sync as sync",
                      (self.root / "first-staged-alias.py").read_bytes())
        self.assertEqual(installed_alias.read_bytes(), original_alias)
        self.assert_original_sources()
        self.assertEqual(list(self.root.glob(".sdk-generation.*")), [])

    def staged_project(self):
        stage = self.staging_root / "stage"
        project = stage / "project"
        stage.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(self.root / "openapi.json", stage / "canonical-openapi.json")
        for name in PACKAGE_FILES:
            path = project / "busbar_admin" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# new package\n")
        (project / "setup.py").write_text('setup(python_requires=">=3.10, <4")\n')
        (project / "README.md").write_text("new readme\n")
        return stage, project

    def test_publication_validates_before_replacing_any_artifact(self):
        stage, project = self.staged_project()
        (project / "busbar_admin/client.py").write_text("malformed !\n")
        with self.assertRaises(SyntaxError):
            publish(stage, "busbar_admin", self.root)
        self.assert_original_sources()
        self.assertFalse((stage / "recovery-needed").exists())

    def test_publication_rejects_schema_changed_before_lock_acquisition(self):
        stage, _ = self.staged_project()
        flock = fcntl.flock
        changed = b'{"openapi":"3.1.0"}\n'

        def finish_schema_update(fd, operation):
            self.assertEqual(operation, fcntl.LOCK_EX)
            (self.root / "openapi.json").write_bytes(changed)
            (self.root / ".busbar-openapi-sha256").write_text(hashlib.sha256(changed).hexdigest() + "\n")
            flock(fd, operation)

        with patch("scripts.publish_generated.fcntl.flock", side_effect=finish_schema_update) as lock:
            with self.assertRaisesRegex(RuntimeError, "snapshot differs from current openapi.json"):
                publish(stage, "busbar_admin", self.root)

        lock.assert_called_once()
        self.assert_original_sources()
        self.assertFalse((stage / "recovery-needed").exists())

    def test_publication_rejects_current_schema_with_bad_pin(self):
        stage, _ = self.staged_project()
        (self.root / ".busbar-openapi-sha256").write_text("0" * 64 + "\n")
        with self.assertRaisesRegex(RuntimeError, "SHA-256 does not match"):
            publish(stage, "busbar_admin", self.root)
        self.assert_original_sources()
        self.assertFalse((stage / "recovery-needed").exists())

    def test_publication_rolls_back_if_last_artifact_cannot_be_installed(self):
        stage, project = self.staged_project()
        replace = os.replace

        def fail_last(source, target):
            self.assertTrue((stage / "recovery-needed").is_file())
            self.assertTrue(target.is_file())
            if source == project / "README.md":
                self.assertEqual((self.root / "busbar_admin/__init__.py").read_text(), "# new package\n")
                self.assertIn('python_requires=">=3.10, <4"', (self.root / "setup.py").read_text())
                raise OSError("fixture replacement failure")
            return replace(source, target)

        with (
            patch("scripts.publish_generated.os.replace", side_effect=fail_last),
            patch("scripts.publish_generated._swap_directories", wraps=_swap_directories) as swap,
        ):
            with self.assertRaisesRegex(OSError, "fixture replacement failure"):
                publish(stage, "busbar_admin", self.root)
        self.assertEqual(swap.call_count, 2)
        self.assert_original_sources()
        self.assertFalse((self.root / "busbar_admin/client.py").exists())
        self.assertEqual((project / "busbar_admin/__init__.py").read_text(), "# new package\n")
        self.assertFalse((stage / "recovery-needed").exists())

    def test_publication_retains_recovery_marker_if_rollback_fails(self):
        stage, project = self.staged_project()
        recovery = stage / "recovery-needed"

        def interrupt_swap(source, destination):
            self.assertTrue(recovery.is_file())
            if (source / "__init__.py").read_text() == "# new package\n":
                _swap_directories(source, destination)
                raise InterruptedError("interrupted after swap")
            raise OSError("rollback failed")

        with patch("scripts.publish_generated._swap_directories", side_effect=interrupt_swap):
            with self.assertRaisesRegex(OSError, "^rollback failed$"):
                publish(stage, "busbar_admin", self.root)
        self.assertTrue(recovery.is_file())
        self.assertEqual((project / "busbar_admin/__init__.py").read_text(), ORIGINAL["busbar_admin/__init__.py"])

    def test_publication_preserves_exchange_error_with_dangling_destination(self):
        stage, project = self.staged_project()
        destination = self.root / "busbar_admin"
        shutil.rmtree(destination)
        missing_target = self.root / "missing-package"
        destination.symlink_to(missing_target, target_is_directory=True)
        exchange_error = OSError("directory exchange failed")

        with patch("scripts.publish_generated._swap_directories", side_effect=exchange_error) as swap:
            with self.assertRaises(OSError) as raised:
                publish(stage, "busbar_admin", self.root)

        self.assertIs(raised.exception, exchange_error)
        swap.assert_called_once_with(project / "busbar_admin", destination)
        self.assertEqual(destination.readlink(), missing_target)
        self.assertFalse((stage / "recovery-needed").exists())

    def test_publication_installs_the_complete_staged_set(self):
        stage, project = self.staged_project()
        package = self.root / "busbar_admin"
        inode = package.stat().st_ino
        publish(stage, "busbar_admin", self.root)
        self.assertEqual((package / "__init__.py").read_text(), "# new package\n")
        self.assertIn('python_requires=">=3.10, <4"', (self.root / "setup.py").read_text())
        self.assertEqual((self.root / "GENERATED_CLIENT.md").read_text(), "new readme\n")
        self.assertEqual((project / "busbar_admin").stat().st_ino, inode)
        self.assertEqual((project / "busbar_admin/__init__.py").read_text(), ORIGINAL["busbar_admin/__init__.py"])
        self.assertFalse((stage / "recovery-needed").exists())

    def test_first_install_does_not_require_directory_exchange(self):
        shutil.rmtree(self.root / "busbar_admin")
        stage, _ = self.staged_project()
        with patch("scripts.publish_generated._swap_directories") as swap:
            publish(stage, "busbar_admin", self.root)
        swap.assert_not_called()
        self.assertEqual((self.root / "busbar_admin/__init__.py").read_text(), "# new package\n")

    def test_publication_requires_errors_and_api_init(self):
        for missing in ("errors.py", "api/__init__.py"):
            with self.subTest(missing=missing):
                stage, project = self.staged_project()
                (project / "busbar_admin" / missing).unlink()
                with self.assertRaisesRegex(RuntimeError, f"Missing staged SDK file: busbar_admin/{missing}"):
                    publish(stage, "busbar_admin", self.root)
                self.assert_original_sources()
                shutil.rmtree(stage)

    def test_publication_validates_operation_coverage_and_internal_imports(self):
        stage, project = self.staged_project()
        spec = (
            b'{"paths": {"/api/v1/admin/info": {"get": {"operationId": "GetInfo"}}, '
            b'"/api/v1/admin/audit/stream": {"get": {"operationId": "GetAuditStream", '
            b'"responses": {"200": {"content": {"text/event-stream": {}}}}}}}}\n'
        )
        (self.root / "openapi.json").write_bytes(spec)
        (self.root / ".busbar-openapi-sha256").write_text(hashlib.sha256(spec).hexdigest() + "\n")
        shutil.copyfile(self.root / "openapi.json", stage / "canonical-openapi.json")
        with self.assertRaisesRegex(RuntimeError, "Missing generated operation module: busbar_admin/api/default/get_info.py"):
            publish(stage, "busbar_admin", self.root)

        op_file = project / "busbar_admin/api/default/get_info.py"
        op_file.write_text("from ... import errors\n")
        with self.assertRaisesRegex(RuntimeError, "Missing generated endpoint function"):
            publish(stage, "busbar_admin", self.root)

        stub_funcs = (
            "def sync_detailed(): ...\n"
            "def sync(): ...\n"
            "async def asyncio_detailed(): ...\n"
            "async def asyncio(): ...\n"
        )
        op_file.write_text(stub_funcs)
        stream_file = project / "busbar_admin/api/default/get_audit_stream.py"
        stream_file.write_text(stub_funcs)
        with self.assertRaisesRegex(RuntimeError, "stream_asyncio, stream_sync"):
            publish(stage, "busbar_admin", self.root)

        stream_file.write_text(stub_funcs + "def stream_sync(): ...\nasync def stream_asyncio(): ...\n")
        op_file.write_text("from ...models.missing_model import MissingModel\n" + stub_funcs)
        with self.assertRaisesRegex(RuntimeError, "Broken internal import"):
            publish(stage, "busbar_admin", self.root)

        op_file.write_text("from ... import errors\n" + stub_funcs)
        publish(stage, "busbar_admin", self.root)
        self.assertTrue((self.root / "busbar_admin/api/default/get_info.py").is_file())

    def test_publication_refuses_dirty_or_untracked_package_files_unless_forced(self):
        env = clean_git_env()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True, env=env)
        subprocess.run(["git", "-C", str(self.root), "add", "busbar_admin", "setup.py", "GENERATED_CLIENT.md", "openapi.json", ".busbar-openapi-sha256"], check=True, env=env)
        subprocess.run(
            [
                "git",
                "-C",
                str(self.root),
                "-c",
                "core.hooksPath=/dev/null",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "--no-gpg-sign",
                "-qm",
                "fixture",
            ],
            check=True,
            env=env,
        )

        # Untracked file under busbar_admin/ is refused without force=True.
        untracked = self.root / "busbar_admin/local_notes.py"
        untracked.write_text("# local\n")
        stage, _ = self.staged_project()
        with self.assertRaisesRegex(RuntimeError, "Refusing to overwrite dirty or untracked"):
            publish(stage, "busbar_admin", self.root)
        self.assertEqual(untracked.read_text(), "# local\n")
        self.assert_original_sources()

        # Dirty tracked file under busbar_admin/ is also refused without force=True.
        untracked.unlink()
        (self.root / "busbar_admin/__init__.py").write_text("# dirty edit\n")
        with self.assertRaisesRegex(RuntimeError, "Refusing to overwrite dirty or untracked"):
            publish(stage, "busbar_admin", self.root)
        self.assertEqual((self.root / "busbar_admin/__init__.py").read_text(), "# dirty edit\n")

        # Failing git probe inside a checkout must fail closed unless --force is given.
        failing_probe = subprocess.CompletedProcess(
            ["git"], 128, "", "fatal: detected dubious ownership in repository"
        )
        with patch("scripts.publish_generated.subprocess.run", return_value=failing_probe):
            with self.assertRaisesRegex(RuntimeError, "--force.*detected dubious ownership"):
                publish(stage, "busbar_admin", self.root)

        # Repository root mismatch must also fail closed unless --force is given.
        mismatched_probe = subprocess.CompletedProcess(["git"], 0, str(self.root.parent) + "\n", "")
        with patch("scripts.publish_generated.subprocess.run", return_value=mismatched_probe):
            with self.assertRaisesRegex(RuntimeError, "--force"):
                publish(stage, "busbar_admin", self.root)

        # force=True replaces cleanly even if git inspection would fail.
        with patch("scripts.publish_generated.subprocess.run", return_value=failing_probe):
            publish(stage, "busbar_admin", self.root, force=True)
        self.assertEqual((self.root / "busbar_admin/__init__.py").read_text(), "# new package\n")
