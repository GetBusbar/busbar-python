import ast
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReleaseMetadata(unittest.TestCase):
    def test_setup_only_discovers_sdk_packages(self):
        tree = ast.parse((ROOT / "setup.py").read_text())
        setup = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "setup"
        )
        discover = next(arg.value for arg in setup.keywords if arg.arg == "packages")
        self.assertIsInstance(discover, ast.Call)
        self.assertEqual(discover.func.id, "find_packages")
        self.assertEqual(
            {arg.arg: ast.literal_eval(arg.value) for arg in discover.keywords},
            {"include": ["busbar_admin", "busbar_admin.*"]},
        )
        self.assertIn("prune tests", (ROOT / "MANIFEST.in").read_text().splitlines())

    def test_readme_matches_pinned_engine_snapshot(self):
        spec = json.loads((ROOT / "openapi.json").read_text())
        revision = (ROOT / ".busbar-engine-rev").read_text().strip()
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f"Engine {spec['info']['version']} (revision `{revision[:8]}`)", readme)
