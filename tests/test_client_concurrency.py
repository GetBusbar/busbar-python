import asyncio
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

    def test_losing_candidate_keeps_shared_transports_open(self):
        class CloseSensitiveTransport(httpx2.MockTransport):
            closed = False

            def close(self):
                self.closed = True

            async def aclose(self):
                self.close()

        for asynchronous in (False, True):
            for mounted in (False, True):
                with self.subTest(asynchronous=asynchronous, mounted=mounted):
                    def respond(request):
                        if transport.closed:
                            raise RuntimeError("shared transport is closed")
                        return httpx2.Response(200, text="shared transport")

                    transport = CloseSensitiveTransport(respond)
                    options = {"mounts": {"https://example.test": transport}} if mounted else {"transport": transport}
                    client = Client(base_url="https://example.test", httpx_args={"trust_env": False, **options})
                    both_started = threading.Barrier(2)
                    candidates = []
                    candidates_lock = threading.Lock()
                    constructor = httpx2.AsyncClient if asynchronous else httpx2.Client
                    getter = client.get_async_httpx_client if asynchronous else client.get_httpx_client

                    def construct(**kwargs):
                        candidate = constructor(**kwargs)
                        with candidates_lock:
                            candidates.append(candidate)
                        both_started.wait(timeout=5)
                        return candidate

                    async def request_and_close(winner):
                        try:
                            return await winner.get("/")
                        finally:
                            await winner.aclose()

                    target = f"busbar_admin.client.httpx2.{constructor.__name__}"
                    with patch(target, side_effect=construct), ThreadPoolExecutor(max_workers=2) as executor:
                        first = executor.submit(getter)
                        second = executor.submit(getter)
                        winner = first.result(timeout=5)
                        self.assertIs(winner, second.result(timeout=5))
                    try:
                        self.assertEqual(len(candidates), 2)
                        loser = next(candidate for candidate in candidates if candidate is not winner)
                        self.assertTrue(loser.is_closed)
                        self.assertFalse(transport.closed)
                        response = asyncio.run(request_and_close(winner)) if asynchronous else winner.get("/")
                        self.assertEqual(response.status_code, 200)
                        self.assertEqual(response.text, "shared transport")
                    finally:
                        if asynchronous:
                            if not winner.is_closed:
                                asyncio.run(winner.aclose())
                        else:
                            winner.close()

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

    def test_request_retries_after_concurrent_context_entry_retires_client(self):
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                client = Client(
                    base_url="https://example.test",
                    httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200))},
                )
                getter_name = "get_async_httpx_client" if asynchronous else "get_httpx_client"
                getter = getattr(Client, getter_name)
                acquired = threading.Event()
                retired = threading.Event()
                first_clients = []

                def pause_first_get(sdk):
                    transport_client = getter(sdk)
                    if not acquired.is_set():
                        first_clients.append(transport_client)
                        acquired.set()
                        if not retired.wait(5):
                            raise AssertionError("context entry did not retire the first client")
                    return transport_client

                async def enter_async():
                    async with client:
                        self.fail("context entry should fail")

                def request():
                    kwargs = {"method": "GET", "url": "/"}
                    if asynchronous:
                        return asyncio.run(client._async_request(kwargs))
                    return client._request(kwargs)

                entry_method = "__aenter__" if asynchronous else "__enter__"
                with patch.object(Client, getter_name, pause_first_get), ThreadPoolExecutor(1) as executor:
                    pending = executor.submit(request)
                    try:
                        self.assertTrue(acquired.wait(5))
                        old_client = first_clients[0]
                        with patch.object(old_client, entry_method, side_effect=ValueError("entry failed")):
                            with self.assertRaisesRegex(ValueError, "entry failed"):
                                if asynchronous:
                                    asyncio.run(enter_async())
                                else:
                                    with client:
                                        self.fail("context entry should fail")
                        client._httpx_args["transport"] = httpx2.MockTransport(lambda request: httpx2.Response(200))
                    finally:
                        retired.set()
                    self.assertEqual(pending.result(timeout=5).status_code, 200)
                self.assertTrue(old_client.is_closed)
                new_client = getter(client)
                self.assertIsNot(new_client, old_client)
                if asynchronous:
                    asyncio.run(new_client.aclose())
                else:
                    new_client.close()
