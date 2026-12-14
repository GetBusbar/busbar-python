import unittest
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import get_api_v1_admin_openapi_json, get_keys
from busbar_admin.types import Unset


class ClientContextOwnership(unittest.TestCase):
    def test_query_omits_unset_instance(self):
        def handle(request):
            self.assertEqual(dict(request.url.params), {"prefix": "example"})
            return httpx2.Response(204)

        client = Client(
            base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
        )
        with client:
            response = get_keys.sync_detailed(client=client, prefix="example", limit=Unset())
        self.assertEqual(response.status_code, 204)

    def test_replacing_sdk_client_defers_close_until_request_finishes(self):
        with httpx2.Client() as replacement:
            def handle(request):
                client.set_httpx_client(replacement)
                self.assertFalse(original.is_closed)
                with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                    client.set_httpx_client(original)
                return httpx2.Response(200, json={})

            client = Client(
                base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
            )
            original = client.get_httpx_client()
            self.addCleanup(original.close)
            with patch.object(original, "close", wraps=original.close) as closing:
                response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                closing.assert_called_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b"{}")
            self.assertTrue(original.is_closed)

    def test_completed_request_returns_response_when_displaced_close_fails(self):
        with httpx2.Client() as replacement:
            def handle(request):
                client.set_httpx_client(replacement)
                return httpx2.Response(200, content=b'{"receipt":"completed"}')

            client = Client(
                base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
            )
            original = client.get_httpx_client()
            self.addCleanup(original.close)
            with patch.object(original, "close", side_effect=OSError("close failed")) as closing:
                with self.assertWarnsRegex(ResourceWarning, "Failed to close displaced httpx client: close failed"):
                    response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                closing.assert_called_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b'{"receipt":"completed"}')

    def test_sync_context_preserves_entry_error_when_displaced_close_fails(self):
        client = Client(base_url="https://example.test")
        original = client.get_httpx_client()
        self.addCleanup(original.close)
        entry_error = ValueError("enter failed")
        close_error = OSError("close failed")

        with httpx2.Client() as replacement:
            def enter():
                client.set_httpx_client(replacement)
                raise entry_error

            with (
                patch.object(original, "__enter__", side_effect=enter),
                patch.object(original, "close", side_effect=close_error) as closing,
            ):
                with self.assertRaises(ValueError) as raised:
                    with client:
                        self.fail("context should fail to enter")
                closing.assert_called_once()
        self.assertIs(raised.exception, entry_error)
        self.assertIs(raised.exception.__cause__, close_error)

    def test_cannot_reinstall_closing_or_closed_sync_client(self):
        for enter_fails in (False, True):
            with self.subTest(enter_fails=enter_fails), httpx2.Client() as replacement:
                client = Client(base_url="https://example.test")
                original = client.get_httpx_client()
                close_original = original.close
                self.addCleanup(close_original)

                def assert_reinstall_rejected():
                    with self.assertRaisesRegex(RuntimeError, "^Cannot install a closed or closing httpx client$"):
                        client.set_httpx_client(original)
                    self.assertIs(client.get_httpx_client(), replacement)

                def close():
                    self.assertFalse(original.is_closed)
                    assert_reinstall_rejected()
                    close_original()

                def enter():
                    client.set_httpx_client(replacement)
                    raise ValueError("enter failed")

                with patch.object(original, "close", side_effect=close) as closing:
                    if enter_fails:
                        with patch.object(original, "__enter__", side_effect=enter):
                            with self.assertRaisesRegex(ValueError, "enter failed"):
                                with client:
                                    self.fail("context should fail to enter")
                    else:
                        client.set_httpx_client(replacement)
                    closing.assert_called_once()
                self.assertTrue(original.is_closed)
                assert_reinstall_rejected()

    def test_replacing_warmed_sdk_client_closes_it_at_the_right_time(self):
        for in_context in (False, True):
            with self.subTest(in_context=in_context):
                client = Client(base_url="https://example.test", httpx_args={
                    "transport": httpx2.MockTransport(lambda request: httpx2.Response(200)),
                })
                original = client.get_httpx_client()
                self.addCleanup(original.close)
                replacement = httpx2.Client()
                self.addCleanup(replacement.close)
                if in_context:
                    with client:
                        original.get("/")
                        client.set_httpx_client(replacement)
                        self.assertFalse(original.is_closed)
                else:
                    original.get("/")
                    client.set_httpx_client(replacement)
                self.assertTrue(original.is_closed)
                self.assertIs(client.get_httpx_client(), replacement)
                self.assertFalse(replacement.is_closed)

    def test_sync_context_closes_original_after_client_replacement(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                client = cls(base_url="https://example.test", **kwargs)
                original = httpx2.Client(transport=httpx2.MockTransport(lambda request: httpx2.Response(200)))
                replacement = httpx2.Client(transport=httpx2.MockTransport(lambda request: httpx2.Response(200)))
                client.set_httpx_client(original)
                try:
                    with client as entered:
                        self.assertIs(entered, client)
                        self.assertIs(client.get_httpx_client(), original)
                        self.assertFalse(original.is_closed)
                        client.set_httpx_client(replacement)
                        self.assertIs(client.get_httpx_client(), replacement)
                    self.assertTrue(original.is_closed)
                    self.assertFalse(replacement.is_closed)
                finally:
                    original.close()
                    replacement.close()


class AsyncClientContextOwnership(unittest.IsolatedAsyncioTestCase):
    async def test_completed_request_returns_response_when_displaced_close_fails(self):
        async with httpx2.AsyncClient() as replacement:
            async def handle(request):
                client.set_async_httpx_client(replacement)
                return httpx2.Response(200, content=b'{"receipt":"completed"}')

            client = Client(
                base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
            )
            original = client.get_async_httpx_client()
            self.addAsyncCleanup(original.aclose)
            with patch.object(original, "aclose", side_effect=OSError("close failed")) as closing:
                with self.assertWarnsRegex(ResourceWarning, "Failed to close displaced httpx client: close failed"):
                    response = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                closing.assert_awaited_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b'{"receipt":"completed"}')

    async def test_replacing_sdk_client_defers_close_until_request_finishes(self):
        async with httpx2.AsyncClient() as replacement:
            async def handle(request):
                client.set_async_httpx_client(replacement)
                await client.aclose_displaced_clients()
                self.assertFalse(original.is_closed)
                return httpx2.Response(200, json={})

            client = Client(
                base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
            )
            original = client.get_async_httpx_client()
            self.addAsyncCleanup(original.aclose)
            with patch.object(original, "aclose", wraps=original.aclose) as closing:
                response = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                self.assertTrue(original.is_closed)
                await client.aclose_displaced_clients()
                closing.assert_awaited_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b"{}")

    async def test_async_context_preserves_body_error_when_displaced_close_fails(self):
        class BodyError(Exception):
            pass

        client = Client(base_url="https://example.test")
        original = client.get_async_httpx_client()
        self.addAsyncCleanup(original.aclose)
        replacement = httpx2.AsyncClient()
        self.addAsyncCleanup(replacement.aclose)
        client.set_async_httpx_client(replacement)
        body_error = BodyError("body failed")
        close_error = OSError("close failed")

        with patch.object(original, "aclose", side_effect=close_error):
            with self.assertRaises(BodyError) as raised:
                async with client:
                    raise body_error
        self.assertIs(raised.exception, body_error)
        self.assertIs(raised.exception.__cause__, close_error)

    async def test_cannot_reinstall_closing_or_closed_async_client(self):
        client = Client(base_url="https://example.test")
        original = client.get_async_httpx_client()
        close_original = original.aclose
        self.addAsyncCleanup(close_original)
        async with httpx2.AsyncClient() as replacement:
            client.set_async_httpx_client(replacement)

            def assert_reinstall_rejected():
                with self.assertRaisesRegex(RuntimeError, "^Cannot install a closed or closing httpx client$"):
                    client.set_async_httpx_client(original)
                self.assertIs(client.get_async_httpx_client(), replacement)

            async def close():
                self.assertFalse(original.is_closed)
                assert_reinstall_rejected()
                await close_original()

            with patch.object(original, "aclose", side_effect=close) as closing:
                await client.aclose_displaced_clients()
                closing.assert_awaited_once()
            self.assertTrue(original.is_closed)
            assert_reinstall_rejected()

    async def test_replacing_warmed_sdk_client_cleans_it_up(self):
        for cleanup in ("explicit", "next_context", "entered_context"):
            with self.subTest(cleanup=cleanup):
                client = Client(base_url="https://example.test", httpx_args={
                    "transport": httpx2.MockTransport(lambda request: httpx2.Response(200)),
                })
                original = client.get_async_httpx_client()
                replacement = httpx2.AsyncClient()
                try:
                    if cleanup == "entered_context":
                        async with client:
                            await original.get("/")
                            client.set_async_httpx_client(replacement)
                            self.assertFalse(original.is_closed)
                    else:
                        await original.get("/")
                        client.set_async_httpx_client(replacement)
                        self.assertFalse(original.is_closed)
                        if cleanup == "explicit":
                            await client.aclose_displaced_clients()
                        else:
                            async with client:
                                self.assertFalse(original.is_closed)
                    self.assertTrue(original.is_closed)
                    self.assertIs(client.get_async_httpx_client(), replacement)
                    self.assertEqual(replacement.is_closed, cleanup == "next_context")
                finally:
                    if not original.is_closed:
                        await original.aclose()
                    if not replacement.is_closed:
                        await replacement.aclose()

    async def test_async_context_closes_original_after_client_replacement(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                client = cls(base_url="https://example.test", **kwargs)
                original = httpx2.AsyncClient(transport=httpx2.MockTransport(lambda request: httpx2.Response(200)))
                replacement = httpx2.AsyncClient(transport=httpx2.MockTransport(lambda request: httpx2.Response(200)))
                client.set_async_httpx_client(original)
                try:
                    async with client as entered:
                        self.assertIs(entered, client)
                        self.assertIs(client.get_async_httpx_client(), original)
                        self.assertFalse(original.is_closed)
                        client.set_async_httpx_client(replacement)
                        self.assertIs(client.get_async_httpx_client(), replacement)
                    self.assertTrue(original.is_closed)
                    self.assertFalse(replacement.is_closed)
                finally:
                    await original.aclose()
                    await replacement.aclose()
