import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# The generator (openapi-python-client 0.30.0, GHSA-jg6c-wvfg-fx69) emits httpx2; no httpx import or attribute may remain.
LEGACY = re.compile(r"^\s*(?:import httpx[ \t]*$|from httpx\b)|(?<![\w.])httpx\.[A-Za-z_]", re.MULTILINE)
SOURCES = ("busbar_admin", "templates", "tests", "bench")


class Httpx2OnlyTest(unittest.TestCase):
    def test_no_legacy_httpx_references(self) -> None:
        offenders = []
        for top in SOURCES:
            for path in sorted((ROOT / top).rglob("*")):
                if path.suffix not in {".py", ".jinja"} or path.name == Path(__file__).name:
                    continue
                if LEGACY.search(path.read_text(encoding="utf-8")):
                    offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [])

    def test_package_requires_httpx2(self) -> None:
        setup = (ROOT / "setup.py").read_text(encoding="utf-8")
        self.assertIn("httpx2", setup)
        self.assertNotRegex(setup, r'"httpx\s*[<>=]')


if __name__ == "__main__":
    unittest.main()
