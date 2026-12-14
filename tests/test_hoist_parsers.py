import textwrap
import unittest
from pathlib import Path

from scripts.hoist_parsers import hoist


class HoistParserBindings(unittest.TestCase):
    def test_keeps_helper_local_when_its_name_has_another_binding(self):
        source = textwrap.dedent("""\
            def parse(override):
                def _parse_value(value: object) -> str:
                    return str(value)

                if override:
                    _parse_value = repr
                return _parse_value("value")
            """)
        rewritten = hoist(source, Path("fixture.py"))
        self.assertEqual(rewritten, source)
        namespace = {}
        exec(rewritten, namespace)
        self.assertEqual(namespace["parse"](False), "value")
        self.assertEqual(namespace["parse"](True), "'value'")
