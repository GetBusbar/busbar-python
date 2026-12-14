import unittest
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient, Client


class ClientContextOwnership(unittest.TestCase):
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
