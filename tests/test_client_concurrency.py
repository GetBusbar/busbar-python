import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from busbar_admin import AuthenticatedClient, Client


class ClientConcurrency(unittest.TestCase):
    def test_lazy_transport_is_constructed_once(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous):
                    kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                    client = cls(base_url="https://example.test", **kwargs)
                    first_constructing = threading.Event()
                    second_attempting = threading.Event()
                    release_constructor = threading.Event()
                    created = []
                    original_lock = client._client_lock

                    class ObservedLock:
                        def __enter__(self):
                            if first_constructing.is_set():
                                second_attempting.set()
                            original_lock.acquire()
                            return self

                        def __exit__(self, *args):
                            original_lock.release()

                    client._client_lock = ObservedLock()

                    def construct(**options):
                        value = object()
                        created.append(value)
                        if len(created) == 1:
                            first_constructing.set()
                        else:
                            second_attempting.set()
                        if not release_constructor.wait(timeout=5):
                            raise AssertionError("constructor was not released")
                        return value

                    getter = client.get_async_httpx_client if asynchronous else client.get_httpx_client
                    target = (
                        "busbar_admin.client.httpx2.AsyncClient" if asynchronous else "busbar_admin.client.httpx2.Client"
                    )
                    with patch(target, side_effect=construct), ThreadPoolExecutor(max_workers=2) as executor:
                        try:
                            first = executor.submit(getter)
                            self.assertTrue(first_constructing.wait(timeout=5), "first constructor did not start")
                            second = executor.submit(getter)
                            self.assertTrue(
                                second_attempting.wait(timeout=5), "second caller did not attempt initialization"
                            )
                        finally:
                            release_constructor.set()
                        self.assertIs(first.result(timeout=5), second.result(timeout=5))
                    self.assertEqual(len(created), 1)
