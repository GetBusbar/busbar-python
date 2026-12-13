import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.publish_generated import publish

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = {
    "busbar_admin/__init__.py": "# original package\n",
    "setup.py": "# original setup\n",
    "GENERATED_CLIENT.md": "original readme\n",
}
PACKAGE_FILES = (
    "__init__.py", "client.py", "types.py", "py.typed", "api/default/__init__.py", "models/__init__.py",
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
        self.staging_root = self.root / "staging"
        self.staging_root.mkdir()

    def assert_original_sources(self):
        for name, value in ORIGINAL.items():
            self.assertEqual((self.root / name).read_text(), value)

    def make(self, generator_version, generator_body):
        binary = self.root / "openapi-python-client"
        binary.write_text(
            "#!/bin/sh\n"
            'if [ "$1" = "--version" ]; then\n'
            f'    echo "openapi-python-client version: {generator_version}"\n'
            "    exit 0\n"
            "fi\n"
            "touch generator-invoked\n"
            + generator_body
        )
        binary.chmod(0o755)
        return subprocess.run(
            ["make", "generate", "GENERATOR_VERSION=test-fixture"],
            cwd=self.root,
            env={**os.environ, "PATH": f"{self.root}:{os.environ['PATH']}"},
            capture_output=True,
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
        scripts.mkdir()
        shutil.copyfile(ROOT / "scripts/generate_compatibility.py", scripts / "generate_compatibility.py")
        shutil.copyfile(ROOT / "openapi.json", self.root / "openapi.json")
        result = self.make("test-fixture", (
            'while [ "$1" != "--output-path" ]; do shift; done\n'
            'mkdir -p "$2/busbar_admin/api/default"\n'
            'echo "# new setup" > "$2/setup.py"\n'
            'echo "new readme" > "$2/README.md"\n'
        ))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"Missing generated compatibility target", result.stderr)
        self.assert_original_sources()
        self.assertEqual(list(self.root.glob(".sdk-generation.*")), [])

    def staged_project(self):
        stage = self.staging_root / "stage"
        project = stage / "project"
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

    def test_publication_rolls_back_if_last_artifact_cannot_be_installed(self):
        stage, project = self.staged_project()
        replace = Path.replace

        def fail_last(source, target):
            if source == project / "README.md":
                raise OSError("fixture replacement failure")
            return replace(source, target)

        with patch.object(Path, "replace", fail_last):
            with self.assertRaisesRegex(OSError, "fixture replacement failure"):
                publish(stage, "busbar_admin", self.root)
        self.assert_original_sources()
        self.assertFalse((self.root / "busbar_admin/client.py").exists())

    def test_publication_installs_the_complete_staged_set(self):
        stage, _ = self.staged_project()
        publish(stage, "busbar_admin", self.root)
        self.assertEqual((self.root / "busbar_admin/__init__.py").read_text(), "# new package\n")
        self.assertIn('python_requires=">=3.10, <4"', (self.root / "setup.py").read_text())
        self.assertEqual((self.root / "GENERATED_CLIENT.md").read_text(), "new readme\n")
