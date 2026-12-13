import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The generator (openapi-python-client 0.30.0, GHSA-jg6c-wvfg-fx69) emits httpx2; no httpx import or attribute may remain.
LEGACY_TEMPLATE = re.compile(
    r"\bimport[ \t]+(?:[^#\n]*,[ \t]*)?httpx\b|\bfrom[ \t]+httpx\b|(?<![\w.])httpx\.[A-Za-z_]"
)
SOURCES = ("busbar_admin", "templates", "tests", "bench")


def _is_legacy_module(name: str) -> bool:
    return name == "httpx" or name.startswith("httpx.")


def _uses_legacy_httpx(source: str, path: Path) -> bool:
    if path.suffix == ".jinja":
        source = re.sub(r"\\\r?\n", " ", source)
        return LEGACY_TEMPLATE.search(source) is not None

    for node in ast.walk(ast.parse(source, filename=str(path))):
        if isinstance(node, ast.Import) and any(_is_legacy_module(alias.name) for alias in node.names):
            return True
        if isinstance(node, ast.ImportFrom) and node.module and _is_legacy_module(node.module):
            return True
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "httpx":
            return True
    return False


class Httpx2OnlyTest(unittest.TestCase):
    def test_no_legacy_httpx_references(self) -> None:
        offenders = []
        for top in SOURCES:
            for path in sorted((ROOT / top).rglob("*")):
                if path.suffix not in {".py", ".jinja"}:
                    continue
                if _uses_legacy_httpx(path.read_text(encoding="utf-8"), path):
                    offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [])

    def test_rejects_legacy_imports_in_python_and_templates(self) -> None:
        for path in (Path("fixture.py"), Path("fixture.py.jinja")):
            for source in (
                "import httpx as legacy",
                "import os, httpx",
                "import httpx, os",
                "from httpx import Client",
                "import httpx._client",
                "from httpx._client import Client",
                "import \\\n httpx as legacy",
                "from \\\n httpx import Client",
            ):
                with self.subTest(path=path, source=source):
                    self.assertTrue(_uses_legacy_httpx(source + "\n", path))
            with self.subTest(path=path):
                self.assertFalse(_uses_legacy_httpx("import httpx2\n", path))

    def test_package_requires_httpx2(self) -> None:
        setup = (ROOT / "setup.py").read_text(encoding="utf-8")
        self.assertIn("httpx2", setup)
        self.assertNotRegex(setup, r"""["']httpx\b""")


if __name__ == "__main__":
    unittest.main()
