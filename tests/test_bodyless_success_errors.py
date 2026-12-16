import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import (
    delete_groups_name,
    delete_hooks_name,
    delete_keys_id,
    delete_plugins_file,
    post_chain_break,
    post_plugins_kind_name_reopen,
)
from busbar_admin.errors import UnexpectedStatus
from busbar_admin.models import Error
from tests.wire_fixtures import error_body


# Operations whose success is a bodyless 204, so sync()/asyncio() return None on success.
BODYLESS_OPERATIONS = (
    (delete_keys_id, {"id": "k1"}),
    (delete_groups_name, {"name": "g1"}),
    (delete_hooks_name, {"name": "h1"}),
    (delete_plugins_file, {"file": "p1.wasm"}),
    (post_chain_break, {}),
    (post_plugins_kind_name_reopen, {"kind": "hook", "name": "p1"}),
)
# A documented status (401, 503) and an undocumented one (502) handled by the default parser.
UNPARSEABLE_BODIES = (
    (401, b""),
    (503, b"<html>Service Unavailable</html>"),
    (502, b"Bad Gateway"),
    (503, b'{"error": {}}'),
)


def sdk_with_handler(handler):
    return AuthenticatedClient(
        base_url="https://example.test",
        token="dummy",
        httpx_args={"transport": httpx2.MockTransport(handler)},
    )


class BodylessSuccessErrors(unittest.IsolatedAsyncioTestCase):
    async def test_unparseable_error_never_looks_like_success(self):
        for endpoint, arguments in BODYLESS_OPERATIONS:
            for status, content in UNPARSEABLE_BODIES:

                def handle(request, status=status, content=content):
                    return httpx2.Response(status, content=content)

                with self.subTest(endpoint=endpoint.__name__, status=status, content=content):
                    with sdk_with_handler(handle) as client:
                        with self.assertRaises(UnexpectedStatus) as sync_error:
                            endpoint.sync(client=client, **arguments)
                    async with sdk_with_handler(handle) as client:
                        with self.assertRaises(UnexpectedStatus) as async_error:
                            await endpoint.asyncio(client=client, **arguments)
                    for error in (sync_error.exception, async_error.exception):
                        self.assertEqual(error.status_code, status)
                        self.assertEqual(error.content, content)

    async def test_success_and_typed_errors_are_unchanged(self):
        def success(request):
            return httpx2.Response(204)

        def typed_error(request):
            return httpx2.Response(404, json=error_body("not_found", "missing"))

        for endpoint, arguments in BODYLESS_OPERATIONS:
            with self.subTest(endpoint=endpoint.__name__):
                with sdk_with_handler(success) as client:
                    self.assertIsNone(endpoint.sync(client=client, **arguments))
                async with sdk_with_handler(success) as client:
                    self.assertIsNone(await endpoint.asyncio(client=client, **arguments))
                with sdk_with_handler(typed_error) as client:
                    sync_result = endpoint.sync(client=client, **arguments)
                async with sdk_with_handler(typed_error) as client:
                    async_result = await endpoint.asyncio(client=client, **arguments)
                for result in (sync_result, async_result):
                    self.assertIsInstance(result, Error)
                    self.assertEqual(result.error.code, "not_found")


if __name__ == "__main__":
    unittest.main()
