"""Preventive AST check ensuring non-test Python modules never use ``assert`` (B101)."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKED_DIRS = ("busbar_admin", "scripts", "bench")


class NoAssertInNonTestCodeTest(unittest.TestCase):
    def test_no_assert_statements_in_non_test_python_files(self) -> None:
        offenders: list[str] = []
        checked = 0
        for rel_dir in CHECKED_DIRS:
            base = ROOT / rel_dir
            if not base.is_dir():
                continue
            for path in sorted(base.rglob("*.py")):
                checked += 1
                tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
                for node in ast.walk(tree):
                    if isinstance(node, ast.Assert):
                        offenders.append(f"{path.relative_to(ROOT)}:{node.lineno}")
        self.assertGreater(checked, 0, "expected non-test Python files to inspect")
        self.assertEqual(
            offenders,
            [],
            f"assert statements are stripped under python -O; raise RuntimeError/ValueError instead: {offenders}",
        )


if __name__ == "__main__":
    unittest.main()
