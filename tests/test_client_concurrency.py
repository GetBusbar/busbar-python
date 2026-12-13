import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient, Client


class _FakeSyncClient:
    def __init__(self, closed: list[object]) -> None:
        self._transport = httpx2.MockTransport(lambda request: httpx2.Response(200))
        self._mounts: dict[object, object] = {}
        self.base_url = httpx2.URL("https://example.test")
        self._closed = closed

    def close(self) -> None:
        self._closed.append(self)


class _FakeAsyncClient:
    def __init__(self, closed: list[object]) -> None:
        self._transport = httpx2.MockTransport(lambda request: httpx2.Response(200))
        self._mounts: dict[object, object] = {}
        self.base_url = httpx2.URL("https://example.test")
        self._closed = closed

    async def aclose(self) -> None:
        self._closed.append(self)


class ClientConcurrency(unittest.TestCase):
    def test_lazy_transport_publishes_one_instance_and_closes_duplicate(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous):
                    kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                    client = cls(base_url="https://example.test", **kwargs)
                    both_started = threading.Barrier(2)
                    created: list[object] = []
                    closed: list[object] = []
                    created_lock = threading.Lock()

                    def construct(**options):
                        value = _FakeAsyncClient(closed) if asynchronous else _FakeSyncClient(closed)
                        with created_lock:
                            created.append(value)
                        both_started.wait(timeout=5)
                        return value

                    getter = client.get_async_httpx_client if asynchronous else client.get_httpx_client
                    target = (
                        "busbar_admin.client.httpx2.AsyncClient" if asynchronous else "busbar_admin.client.httpx2.Client"
                    )
                    with patch(target, side_effect=construct), ThreadPoolExecutor(max_workers=2) as executor:
                        first = executor.submit(getter)
                        second = executor.submit(getter)
                        published_first = first.result(timeout=5)
                        published_second = second.result(timeout=5)
                        self.assertIs(published_first, published_second)
                    self.assertEqual(len(created), 2)
                    self.assertEqual(len(closed), 1)
                    self.assertNotIn(published_first, closed)

    def test_sync_construction_does_not_block_async_transport_access(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                client = cls(base_url="https://example.test", **kwargs)
                async_client = client.get_async_httpx_client()
                sync_started = threading.Event()
                release_sync = threading.Event()
                closed: list[object] = []

                def slow_sync(**options):
                    sync_started.set()
                    if not release_sync.wait(timeout=5):
                        raise AssertionError("sync constructor was not released")
                    return _FakeSyncClient(closed)

                with patch("busbar_admin.client.httpx2.Client", side_effect=slow_sync), ThreadPoolExecutor(
                    max_workers=1
                ) as executor:
                    pending_sync = executor.submit(client.get_httpx_client)
                    try:
                        self.assertTrue(sync_started.wait(timeout=5))
                        self.assertIs(client.get_async_httpx_client(), async_client)
                    finally:
                        release_sync.set()
                    self.assertIsInstance(pending_sync.result(timeout=5), _FakeSyncClient)
