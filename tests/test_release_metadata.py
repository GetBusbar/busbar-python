import ast
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def setup_keywords():
    tree = ast.parse((ROOT / "setup.py").read_text())
    setup = next(
        node for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "setup"
    )
    return {arg.arg: arg.value for arg in setup.keywords}


class ReleaseMetadata(unittest.TestCase):
    def test_setup_version_matches_generator_config(self):
        config = (ROOT / "openapi-python-client.yaml").read_text().splitlines()
        override = next(line.partition(":")[2].strip() for line in config if line.startswith("package_version_override:"))
        version = ast.literal_eval(setup_keywords()["version"])
        self.assertEqual(version, json.loads(override))
        self.assertGreaterEqual(tuple(map(int, version.split("."))), (0, 5, 0))

    def test_setup_only_discovers_sdk_packages(self):
        discover = setup_keywords()["packages"]
        self.assertIsInstance(discover, ast.Call)
        self.assertEqual(discover.func.id, "find_packages")
        self.assertEqual(
            {arg.arg: ast.literal_eval(arg.value) for arg in discover.keywords},
            {"include": ["busbar_admin", "busbar_admin.*"]},
        )
        self.assertIn("prune tests", (ROOT / "MANIFEST.in").read_text().splitlines())

    def test_openapi_matches_pinned_digest(self):
        digest = hashlib.sha256((ROOT / "openapi.json").read_bytes()).hexdigest()
        self.assertEqual(digest, (ROOT / ".busbar-openapi-sha256").read_text().strip())

    def test_readme_matches_pinned_engine_snapshot(self):
        spec = json.loads((ROOT / "openapi.json").read_text())
        revision = (ROOT / ".busbar-engine-rev").read_text().strip()
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f"Engine {spec['info']['version']} (revision `{revision[:8]}`)", readme)
        self.assertIn("unreleased", readme.lower())
