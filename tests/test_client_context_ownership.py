import unittest

import httpx2

from busbar_admin import AuthenticatedClient, Client


class ClientContextOwnership(unittest.TestCase):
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
