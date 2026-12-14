"""Pins the generated hot-path shapes (see bench/hot_paths.py) to their unoptimised meaning."""

import ast
import asyncio
import importlib
import sys
import textwrap
import unittest
from http import HTTPStatus
from pathlib import Path

import attrs
import httpx2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from hoist_parsers import hoist  # noqa: E402

from busbar_admin import Client, models  # noqa: E402
from busbar_admin.api.default import get_api_v1_admin_openapi_json  # noqa: E402
from busbar_admin.models import KeyView  # noqa: E402

MODELS = ROOT / "busbar_admin/models"


def _positional_calls(path: Path) -> dict[str, list[str]]:
    """`if cls is X: ... = cls(a, b, ...)` calls in a generated model module."""
    calls = {}
    for node in ast.walk(ast.parse(path.read_text())):
        if (
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Compare)
            and isinstance(node.test.left, ast.Name)
            and node.test.left.id == "cls"
            and isinstance(node.test.ops[0], ast.Is)
        ):
            call = node.body[0].value
            calls[node.test.comparators[0].id] = [arg.id for arg in call.args]
    return calls


class PositionalConstruction(unittest.TestCase):
    def test_positional_arguments_follow_init_order_for_every_model(self):
        checked = 0
        for path in sorted(MODELS.glob("*.py")):
            for class_name, args in _positional_calls(path).items():
                module = importlib.import_module(f"busbar_admin.models.{path.stem}")
                cls = getattr(module, class_name)
                self.assertEqual(args, [field.name for field in attrs.fields(cls) if field.init], path.name)
                checked += 1
        self.assertGreater(checked, 150)

    def test_subclass_keeps_keyword_construction(self):
        class Reordered(KeyView):
            def __init__(self, *, state, labels, created_at, enabled, group, allowed_pools, name, id):
                super().__init__(id, name, allowed_pools, group, enabled, created_at, labels, state)

        data = {
            "id": "k",
            "name": "n",
            "allowed_pools": None,
            "group": "g",
            "enabled": True,
            "created_at": 1,
            "labels": {},
            "state": "active",
            "extra": 1,
        }
        parsed = Reordered.from_dict(data)
        self.assertIs(type(parsed), Reordered)
        self.assertEqual(parsed.to_dict(), data)

    def test_model_imports_are_not_function_level(self):
        for path in sorted(MODELS.glob("*.py")):
            self.assertNotIn("noqa: PLC0415", path.read_text(), path.name)
        self.assertIs(models.key_view.KeyViewLabels, models.KeyViewLabels)


class HoistParsers(unittest.TestCase):
    def test_moves_closure_free_helpers_and_keeps_the_rest(self):
        source = textwrap.dedent(
            """\
            class Model:
                @classmethod
                def from_dict(cls, src):
                    limit = 3

                    def _parse_a(data: object) -> int:
                        return int(data)

                    def _parse_b(data: object) -> int:
                        return min(int(data), limit)

                    for item in src:

                        def _parse_c(data: object) -> int:
                            def _parse_d(value: object) -> int:
                                return int(value)

                            return _parse_d(data)

                        _parse_c(item)
                    return _parse_a(src[0]) + _parse_b(src[1])
            """
        )
        hoisted = hoist(source, Path("model.py"))
        tree = ast.parse(hoisted)
        top = [node.name for node in tree.body if isinstance(node, ast.FunctionDef)]
        self.assertEqual(sorted(top), ["_parse_a", "_parse_c", "_parse_d"])
        nested = [node.name for node in ast.walk(tree.body[-1]) if isinstance(node, ast.FunctionDef)]
        self.assertIn("_parse_b", nested)
        namespace: dict = {}
        exec(compile(hoisted, "model.py", "exec"), namespace)
        self.assertEqual(namespace["Model"].from_dict(["4", "9"]), 7)

    def test_refuses_to_shadow_module_names(self):
        for binding in ("_parse_a = 1", "_parse_a: int = 1", "_parse_a, _parse_b = 1, 2"):
            with self.subTest(binding=binding):
                source = (
                    f"{binding}\n\n\n"
                    "def outer():\n"
                    "    def _parse_a(data):\n"
                    "        return data\n\n"
                    "    return _parse_a(1)\n"
                )
                with self.assertRaisesRegex(SystemExit, "hoisting _parse_a would shadow a module-level name"):
                    hoist(source, Path("model.py"))

    def test_keeps_helpers_with_defaults_in_their_original_scope(self):
        source = textwrap.dedent(
            """\
            def outer(limit):
                def _parse_positional(value=limit):
                    return value

                def _parse_keyword(*, value=None):
                    return value

                return _parse_positional(), _parse_keyword()
            """
        )
        self.assertEqual(hoist(source, Path("model.py")), source)

    def test_generated_package_has_no_hoistable_helpers_left(self):
        for path in sorted((ROOT / "busbar_admin").rglob("*.py")):
            source = path.read_text()
            self.assertEqual(hoist(source, path), source, path.name)


class _Chunks(httpx2.SyncByteStream):
    def __init__(self, chunks):
        self.chunks = chunks

    def __iter__(self):
        yield from self.chunks


class _AsyncChunks(httpx2.AsyncByteStream):
    def __init__(self, chunks):
        self.chunks = chunks

    async def __aiter__(self):
        for chunk in self.chunks:
            yield chunk


class ResponseReader(unittest.TestCase):
    BODY = b'{"padding":"' + b"x" * 200_000 + b'"}'

    def _chunks(self):
        return [self.BODY[i : i + 65_536] for i in range(0, len(self.BODY), 65_536)]

    def _client(self, limit, stream):
        return Client(
            base_url="https://example.test",
            max_response_bytes=limit,
            httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200, stream=stream()))},
        )

    def test_multi_chunk_body_is_exact_at_the_limit_boundary(self):
        size = len(self.BODY)
        with self._client(size, lambda: _Chunks(self._chunks())) as client:
            response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
            self.assertEqual(response.content, self.BODY)
            self.assertEqual(response.parsed["padding"], "x" * 200_000)
        with self._client(size - 1, lambda: _Chunks(self._chunks())) as client:
            with self.assertRaisesRegex(ValueError, "response.*limit"):
                get_api_v1_admin_openapi_json.sync_detailed(client=client)

        async def run(limit):
            async with self._client(limit, lambda: _AsyncChunks(self._chunks())) as client:
                return await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

        self.assertEqual(asyncio.run(run(size)).content, self.BODY)
        with self.assertRaisesRegex(ValueError, "response.*limit"):
            asyncio.run(run(size - 1))

    def test_single_chunk_body_is_cached_without_a_copy(self):
        chunk = b'{"example":"ok"}'
        with self._client(64, lambda: _Chunks([chunk])) as client:
            self.assertIs(get_api_v1_admin_openapi_json.sync_detailed(client=client).content, chunk)

    def test_buffer_chunks_are_cached_as_bytes(self):
        with self._client(64, lambda: _Chunks([bytearray(b'{"a":'), memoryview(b"1}")])) as client:
            content = get_api_v1_admin_openapi_json.sync_detailed(client=client).content
        self.assertIs(type(content), bytes)
        self.assertEqual(content, b'{"a":1}')

    def test_status_codes_keep_their_enum_or_int_type(self):
        for status, expected in ((200, HTTPStatus.OK), (418, HTTPStatus.IM_A_TEAPOT), (599, 599)):
            client = Client(
                base_url="https://example.test",
                httpx_args={"transport": httpx2.MockTransport(lambda request, s=status: httpx2.Response(s, json={}))},
            )
            with client:
                code = get_api_v1_admin_openapi_json.sync_detailed(client=client).status_code
            self.assertIs(type(code), type(expected))
            self.assertEqual(code, expected)


if __name__ == "__main__":
    unittest.main()
