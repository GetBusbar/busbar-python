import asyncio
import threading
import unittest
import warnings
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from unittest.mock import call, patch

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import get_api_v1_admin_openapi_json, get_audit_stream, get_keys
from busbar_admin.types import Unset


def make_client(cls, **httpx_args):
    kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
    return cls(base_url="https://example.test", httpx_args=httpx_args, **kwargs)


class CloseSensitiveTransport(httpx2.MockTransport):
    def __init__(self):
        self.closed = False
        super().__init__(self.respond)

    def respond(self, request):
        if self.closed:
            raise AssertionError("A closed transport was reused")
        return httpx2.Response(204)

    def close(self):
        self.closed = True

    async def aclose(self):
        self.close()


@dataclass(init=False)
class UnhashableTransport(CloseSensitiveTransport):
    pass


class ExitTrackingStreamTransport(CloseSensitiveTransport):
    def __init__(self):
        super().__init__()
        self.exits = []

    def respond(self, request):
        return httpx2.Response(
            200, headers={"content-type": "text/event-stream"}, stream=httpx2.ByteStream(b"data: ok\n\n")
        )

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.exits.append(exc_val)
        self.close()

    async def __aexit__(self, *args):
        self.__exit__(*args)


class SharedContextTransport(CloseSensitiveTransport):
    def __init__(self):
        super().__init__()
        self.entries = 0
        self.exits = []

    def __enter__(self):
        self.entries += 1
        return self

    async def __aenter__(self):
        return self.__enter__()

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.exits.append(exc_val)
        if len(self.exits) == self.entries:
            self.close()

    async def __aexit__(self, *args):
        self.__exit__(*args)


class SingleCloseTransport(SharedContextTransport):
    def close(self):
        if self.closed:
            raise AssertionError("transport closed twice")
        super().close()


class RetryExitTransport(SharedContextTransport):
    def __init__(self, fail_on=(2,)):
        super().__init__()
        self.attempts = []
        self.fail_on = fail_on

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.attempts.append(exc_val)
        if len(self.attempts) in self.fail_on:
            raise OSError("temporary exit failure")
        super().__exit__(exc_type, exc_val, exc_tb)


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
        self._assert_completed_response_after_close_failure(warnings_as_errors=False)

    def test_completed_request_returns_response_when_displaced_close_warning_is_an_error(self):
        self._assert_completed_response_after_close_failure(warnings_as_errors=True)

    def _assert_completed_response_after_close_failure(self, *, warnings_as_errors):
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
                if warnings_as_errors:
                    with warnings.catch_warnings(), self.assertLogs("busbar_admin.client", level="WARNING") as logs:
                        warnings.simplefilter("error", ResourceWarning)
                        response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                    self.assertEqual(len(logs.records), 1)
                    self.assertEqual(logs.records[0].getMessage(),
                                     "Failed to close displaced httpx client: close failed")
                else:
                    with self.assertWarnsRegex(ResourceWarning, "Failed to close displaced httpx client: close failed"):
                        response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                closing.assert_called_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b'{"receipt":"completed"}')

    def test_displaced_sync_close_retries_only_unfinished_transports(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__), httpx2.Client() as replacement:
                primary = httpx2.BaseTransport()
                mount = httpx2.BaseTransport()
                client = make_client(cls, transport=primary, mounts={
                    "http://primary.test": primary, "http://mount.test": mount, "http://alias.test": mount,
                })
                original = client.get_httpx_client()
                close_error = OSError("primary close failed")
                with (
                    patch.object(primary, "close", side_effect=[close_error, None]) as close_primary,
                    patch.object(mount, "close") as close_mount,
                    patch.object(original, "close", wraps=original.close) as close_client,
                ):
                    with self.assertRaises(OSError) as raised:
                        client.set_httpx_client(replacement)
                    self.assertIs(raised.exception, close_error)
                    self.assertTrue(original.is_closed)
                    self.assertIn(original, client._displaced_clients)
                    close_primary.assert_called_once()
                    close_mount.assert_called_once()
                    client.close_displaced_clients()
                    self.assertNotIn(original, client._displaced_clients)
                    self.assertEqual(close_primary.call_count, 2)
                    close_mount.assert_called_once()
                    close_client.assert_called_once()

    def test_interrupted_request_cleanup_leaves_queued_clients_retryable(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                transport = CloseSensitiveTransport()
                client = make_client(cls, transport=transport)
                with client:
                    stream = client._stream_request({"method": "GET", "url": "/"})
                    stream.__enter__()
                # Queue a second owner without entering the active stream's transport.
                queued = client.get_httpx_client()
                replacement = httpx2.Client(transport=CloseSensitiveTransport())
                self.addCleanup(replacement.close)
                client.set_httpx_client(replacement)
                self.assertIn(queued, client._displaced_clients)

                with patch.object(transport, "__exit__", side_effect=KeyboardInterrupt):
                    with self.assertRaises(KeyboardInterrupt):
                        stream.__exit__(None, None, None)

                client.close_displaced_clients()
                self.assertNotIn(queued, client._displaced_clients)
                self.assertNotIn(queued, client._closing_clients)

    def test_sync_context_exit_preserves_first_error_and_retries_unfinished_transports(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                primary, mount, later = (httpx2.BaseTransport() for _ in range(3))
                client = make_client(cls, transport=primary, mounts={
                    "http://first.test": mount, "http://last.test": later, "http://alias.test": later,
                })
                first_error = OSError("primary context exit failed")
                with (
                    patch.object(primary, "__exit__", side_effect=first_error),
                    patch.object(primary, "close") as close_primary,
                    patch.object(mount, "__exit__", side_effect=OSError("mount exit failed")) as exit_mount,
                    patch.object(later, "__exit__") as exit_later,
                    patch.object(mount, "close") as close_mount,
                    patch.object(later, "close") as close_later,
                ):
                    with self.assertRaises(OSError) as raised, client:
                        pass
                    self.assertIs(raised.exception, first_error)
                    close_primary.assert_not_called()
                    exit_mount.assert_called_once_with(None, None, None)
                    self.assertEqual(exit_later.call_args_list, [call(None, None, None), call(None, None, None)])
                    close_mount.assert_not_called()
                    close_later.assert_not_called()
                    with httpx2.Client() as replacement:
                        client.set_httpx_client(replacement)
                        client.close_displaced_clients()
                    close_primary.assert_called_once()
                    close_mount.assert_called_once()
                    close_later.assert_not_called()

    def test_sync_context_retires_client_after_mount_entry_failure(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                primary = UnhashableTransport()
                mount = CloseSensitiveTransport()
                client = make_client(cls, transport=primary, mounts={"http://mount.test": mount})
                original = client.get_httpx_client()
                entry_error = ValueError("mount enter failed")
                with (
                    patch.object(primary, "__enter__", return_value=primary) as enter_primary,
                    patch.object(primary, "close", wraps=primary.close) as close_primary,
                    patch.object(mount, "__enter__", side_effect=entry_error),
                    patch.object(mount, "close", wraps=mount.close) as close_mount,
                ):
                    with self.assertRaises(ValueError) as raised:
                        with client:
                            self.fail("context should fail to enter")
                    self.assertIs(raised.exception, entry_error)
                    self.assertTrue(original.is_closed)
                    enter_primary.assert_called_once()
                    close_primary.assert_called_once()
                    close_mount.assert_called_once()
                    self.assertTrue(primary.closed)
                    self.assertTrue(mount.closed)
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_httpx_client()
                    client._httpx_args["transport"] = CloseSensitiveTransport()
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_httpx_client()
                    client._httpx_args["mounts"] = {"http://mount.test": CloseSensitiveTransport()}
                    client._httpx_args["transport"] = primary
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_httpx_client()
                    replacement = UnhashableTransport()
                    self.assertEqual(primary, replacement)
                    client._httpx_args["transport"] = replacement
                    with client:
                        recovered = client.get_httpx_client()
                        self.assertIsNot(recovered, original)
                        self.assertEqual(recovered.get("/").status_code, 204)
                        self.assertEqual(recovered.get("http://mount.test").status_code, 204)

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

    def test_sync_context_matches_entry_and_exit_counts_for_aliased_transport(self):
        class CountingTransport(httpx2.BaseTransport):
            def __init__(self):
                self.entries = 0
                self.exits = 0

            def __enter__(self):
                self.entries += 1
                return self

            def __exit__(self, *args):
                self.exits += 1

        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = CountingTransport()
                client = make_client(cls, transport=shared, mounts={"https://alias.test": shared})
                with client:
                    self.assertEqual(shared.entries, 2)
                    self.assertEqual(shared.exits, 0)
                self.assertEqual(shared.entries, 2)
                self.assertEqual(shared.exits, 2)

    def test_replacing_sync_client_preserves_shared_custom_transport(self):
        class TrackedTransport(httpx2.BaseTransport):
            def __init__(self):
                self.closed = False

            def handle_request(self, request):
                if self.closed:
                    raise RuntimeError("transport is closed")
                return httpx2.Response(200, content=b'{"ok":true}')

            def close(self):
                self.closed = True

        shared = TrackedTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": shared})
        first = get_api_v1_admin_openapi_json.sync_detailed(client=client)
        self.assertEqual(first.status_code, 200)
        replacement = httpx2.Client(base_url="https://example.test", transport=shared)
        self.addCleanup(replacement.close)
        client.set_httpx_client(replacement)
        self.assertFalse(shared.closed)
        second = get_api_v1_admin_openapi_json.sync_detailed(client=client)
        self.assertEqual(second.status_code, 200)

    def test_exiting_sync_context_preserves_transport_shared_with_replacement(self):
        class TrackedTransport(httpx2.BaseTransport):
            def __init__(self):
                self.closed = False

            def handle_request(self, request):
                if self.closed:
                    raise RuntimeError("transport is closed")
                return httpx2.Response(200, content=b'{"ok":true}')

            def close(self):
                self.closed = True

        shared = TrackedTransport()
        replacement = httpx2.Client(base_url="https://example.test", transport=shared)
        self.addCleanup(replacement.close)
        client = Client(base_url="https://example.test", httpx_args={"transport": shared})
        with client:
            client.set_httpx_client(replacement)
        self.assertFalse(shared.closed)
        resp = get_api_v1_admin_openapi_json.sync_detailed(client=client)
        self.assertEqual(resp.status_code, 200)

    def test_failed_mount_entry_balances_entered_primary_exit(self):
        class CountingTransport(httpx2.BaseTransport):
            def __init__(self):
                self.entries = 0
                self.exits = 0

            def __enter__(self):
                self.entries += 1
                return self

            def __exit__(self, *args):
                self.exits += 1

        class FailingMount(httpx2.BaseTransport):
            def __enter__(self):
                raise ValueError("mount boom")

        primary = CountingTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": primary, "mounts": {"https://m.test": FailingMount()}})
        with self.assertRaisesRegex(ValueError, "mount boom"):
            with client:
                self.fail("must fail entry")
        self.assertEqual(primary.entries, 1)
        self.assertEqual(primary.exits, 1)

    def test_reentering_context_while_displaced_stream_is_open_does_not_close_shared_transport_sync(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                class LeaseStreamTransport(httpx2.BaseTransport):
                    def __init__(self):
                        self.closed = False
                        self.exits = 0

                    def handle_request(self, request):
                        class TwoChunkStream(httpx2.SyncByteStream):
                            def __init__(self, outer):
                                self.outer = outer

                            def __iter__(self):
                                yield b"data: first\n\n"
                                if self.outer.closed:
                                    raise AssertionError("transport closed while displaced stream was open")
                                yield b"data: second\n\n"

                        return httpx2.Response(
                            200,
                            headers={"content-type": "text/event-stream"},
                            stream=TwoChunkStream(self),
                        )

                    def __exit__(self, *args):
                        self.exits += 1
                        self.closed = True

                    def close(self):
                        self.closed = True

                transport = LeaseStreamTransport()
                sdk = make_client(cls, transport=transport)
                with sdk:
                    stream_cm = get_audit_stream.stream_sync(client=sdk)
                    events = stream_cm.__enter__()
                    self.assertEqual(next(events), "data: first\n\n")
                self.assertFalse(transport.closed)
                with self.assertRaisesRegex(RuntimeError, "requests are active"), sdk:
                    self.fail("cannot re-enter a transport with an open stream")
                self.assertFalse(transport.closed)
                self.assertEqual(next(events), "data: second\n\n")
                stream_cm.__exit__(None, None, None)
                self.assertTrue(transport.closed)

    def test_sync_reentry_rejected_before_mount_entry_with_displaced_stream(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                primary = ExitTrackingStreamTransport()
                mount = CloseSensitiveTransport()
                sdk = make_client(cls, transport=primary, mounts={"https://mount.test": mount})
                entry_error = ValueError("mount enter failed")
                with sdk:
                    stream = get_audit_stream.stream_sync(client=sdk)
                    events = stream.__enter__()
                try:
                    with patch.object(mount, "__enter__", side_effect=entry_error) as enter:
                        with self.assertRaisesRegex(RuntimeError, "requests are active"):
                            with sdk:
                                self.fail("context should fail to enter")
                    enter.assert_not_called()
                    self.assertFalse(primary.closed)
                    self.assertEqual(next(events), "data: ok\n\n")
                finally:
                    stream.__exit__(None, None, None)
                self.assertEqual(primary.exits, [None])

    def test_lazy_get_client_refuses_closed_or_closing_sync_transport(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                closed_transport = CloseSensitiveTransport()
                sdk = make_client(cls, transport=closed_transport)
                with sdk:
                    pass
                self.assertTrue(closed_transport.closed)
                with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                    sdk.get_httpx_client()

                in_close = False
                reentrant_error = None

                class ClosingTransport(httpx2.BaseTransport):
                    def close(self):
                        nonlocal in_close, reentrant_error
                        in_close = True
                        try:
                            sdk2.get_httpx_client()
                        except RuntimeError as exc:
                            reentrant_error = exc

                closing_transport = ClosingTransport()
                sdk2 = make_client(cls, transport=closing_transport)
                with sdk2:
                    pass
                self.assertTrue(in_close)
                self.assertIsNotNone(reentrant_error)
                self.assertIn("closed or closing", str(reentrant_error))

    def test_manual_sync_client_exit_defers_close_until_request_finishes_and_unpublishes(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                started = threading.Event()
                release = threading.Event()

                class LeaseTransport(httpx2.BaseTransport):
                    def __init__(self):
                        self.exited = False

                    def handle_request(self, request):
                        started.set()
                        if not release.wait(5):
                            raise RuntimeError("request not released")
                        if self.exited:
                            raise RuntimeError("manual transport exited while request was active")
                        return httpx2.Response(200, content=b"{}")

                    def __enter__(self):
                        return self

                    def __exit__(self, *args):
                        self.exited = True

                transport = LeaseTransport()
                manual = httpx2.Client(base_url="https://example.test", transport=transport)
                sdk = make_client(cls).set_httpx_client(manual)
                with ThreadPoolExecutor(max_workers=1) as pool:
                    try:
                        with sdk:
                            pending = pool.submit(sdk._request, {"method": "GET", "url": "/"})
                            self.assertTrue(started.wait(5))
                        self.assertFalse(transport.exited)
                        self.assertFalse(manual.is_closed)
                        self.assertIsNone(sdk._client)
                    finally:
                        release.set()
                    self.assertEqual(pending.result(timeout=5).status_code, 200)
                self.assertTrue(transport.exited)
                self.assertTrue(manual.is_closed)

    def test_abandoned_stream_gc_under_sync_client_lock_does_not_deadlock(self):
        import gc

        class CyclicTransport(httpx2.BaseTransport):
            def handle_request(self, request):
                class OneChunk(httpx2.SyncByteStream):
                    def __iter__(self):
                        yield b"data: hello\n\n"
                        yield b"data: world\n\n"

                return httpx2.Response(
                    200,
                    headers={"content-type": "text/event-stream"},
                    stream=OneChunk(),
                )

        sdk = Client(base_url="https://example.test", httpx_args={"transport": CyclicTransport()})
        with sdk:
            def abandon():
                cm = get_audit_stream.stream_sync(client=sdk)
                events = cm.__enter__()
                self.assertEqual(next(events), "data: hello\n\n")
                # Reference cycle keeps generator alive until cyclic GC runs.
                cycle = []
                cycle.append((cm, events, cycle))

            abandon()
            with sdk._sync_client_lock:
                gc.collect()
            self.assertFalse(sdk._active_sync_requests)

    def test_requests_cannot_dispatch_during_sync_context_entry(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                entering = threading.Event()
                release = threading.Event()

                class BlockingFailingMount(httpx2.BaseTransport):
                    def __enter__(self):
                        entering.set()
                        if not release.wait(5):
                            raise AssertionError("mount was never released")
                        raise ValueError("mount boom")

                primary = SharedContextTransport()
                sdk = make_client(cls, transport=primary, mounts={"https://m.test": BlockingFailingMount()})
                with ThreadPoolExecutor(max_workers=1) as pool:
                    pending = pool.submit(sdk.__enter__)
                    try:
                        self.assertTrue(entering.wait(5))
                        with self.assertRaisesRegex(RuntimeError, "enter"):
                            get_keys.sync_detailed(client=sdk)
                        self.assertFalse(sdk._active_sync_requests)
                    finally:
                        release.set()
                    with self.assertRaisesRegex(ValueError, "mount boom") as raised:
                        pending.result(timeout=5)
                self.assertEqual(primary.exits, [raised.exception])

    def test_sync_replacement_cannot_enter_shared_mount_before_displaced_dispatch(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                replacement = httpx2.Client(transport=CloseSensitiveTransport(), mounts={"https://m.test": shared})
                self.addCleanup(replacement.close)

                def before_dispatch(request):
                    sdk.set_httpx_client(replacement)
                    with self.assertRaisesRegex(RuntimeError, "requests are active"), sdk:
                        self.fail("cannot enter during the displaced request")
                    self.assertEqual(shared.entries, 0)

                sdk = make_client(cls, transport=shared, event_hooks={"request": [before_dispatch]})
                self.assertEqual(get_keys.sync_detailed(client=sdk).status_code, 204)
                with sdk:
                    self.assertEqual(shared.entries, 1)

    def test_sync_replacement_close_keeps_failed_deferred_exit_retryable(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport()
                later = SharedContextTransport()
                sdk = make_client(cls, transport=shared, mounts={"https://alias.test": shared, "https://m.test": later})
                replacement = httpx2.Client(transport=shared, mounts={"https://m.test": later})
                error = ValueError("original")
                with self.assertRaises(ValueError), sdk:
                    sdk.set_httpx_client(replacement)
                    raise error
                sdk.close_displaced_clients()
                self.assertEqual(shared.attempts, [])
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    replacement.close()
                self.assertTrue(replacement.is_closed)
                self.assertEqual(later.exits, [])
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual(shared.attempts, [error, error, error])
                self.assertEqual(shared.exits, [error, error])
                self.assertEqual(later.exits, [error])

    def test_sync_primary_close_failure_returns_all_unvisited_mount_exits(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = CloseSensitiveTransport()
                replacement = httpx2.Client(transport=primary, mounts=mounts)
                original = ValueError("original")
                with self.assertRaises(ValueError):
                    with sdk:
                        sdk.set_httpx_client(replacement)
                        raise original
                with patch.object(primary, "close", side_effect=OSError("primary failed")):
                    with self.assertRaisesRegex(OSError, "primary failed"):
                        replacement.close()
                self.assertTrue(replacement.is_closed)
                self.assertEqual((first.exits, second.exits), ([], []))
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual((first.exits, second.exits), ([original], [original]))
                self.assertFalse(sdk._displaced_clients)

    def test_sync_replacement_exit_failure_recovers_unvisited_shared_mounts(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = RetryExitTransport(fail_on=(1,))
                replacement = httpx2.Client(transport=primary, mounts=mounts)
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    with replacement:
                        with self.assertRaises(ValueError):
                            with sdk:
                                sdk.set_httpx_client(replacement)
                                raise original
                        raise outer
                self.assertTrue(replacement.is_closed)
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual(first.exits, [original, outer])
                self.assertEqual(second.exits, [original, outer])
                self.assertFalse(sdk._displaced_clients)

    def test_sync_other_sdk_primary_failure_retries_inherited_mounts(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = RetryExitTransport(fail_on=(1,))
                other = make_client(cls, transport=primary, mounts=mounts)
                replacement = other.get_httpx_client()
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    with replacement:
                        with self.assertRaises(ValueError):
                            with sdk:
                                sdk.set_httpx_client(replacement)
                                raise original
                        raise outer
                self.assertTrue(replacement.is_closed)
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual(first.exits, [original, outer])
                self.assertEqual(second.exits, [original, outer])
                self.assertFalse(sdk._displaced_clients)

    def test_sync_preentered_final_replacement_exits_after_both_inherited_contexts(self):
        for cls in (Client, AuthenticatedClient):
            for alias in (False, True):
                with self.subTest(client=cls.__name__, alias=alias):
                    shared = SharedContextTransport()
                    sdk = make_client(cls, transport=shared)
                    middle = httpx2.Client(transport=shared)
                    mounts = {"https://alias.test": shared} if alias else {}
                    final = httpx2.Client(transport=shared, mounts=mounts)
                    first, second, outer = ValueError("A"), ValueError("B"), LookupError("C")
                    with self.assertRaises(LookupError):
                        with final:
                            for replacement, error in ((middle, first), (final, second)):
                                with self.assertRaises(ValueError):
                                    with sdk:
                                        sdk.set_httpx_client(replacement)
                                        raise error
                            self.assertEqual(shared.exits, [])
                            raise outer
                    self.assertEqual(shared.exits, [second, first] + [outer] * (1 + alias))
                    self.assertFalse(sdk._displaced_clients)

    def test_sync_failed_deferred_exit_preserves_caller_managed_exit(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport(fail_on=(1, 2))
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.Client(transport=shared)
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    with replacement:
                        with self.assertRaises(ValueError):
                            with sdk:
                                sdk.set_httpx_client(replacement)
                                raise original
                        raise outer
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    sdk.close_displaced_clients()
                self.assertEqual(shared.attempts, [original, original])
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual(shared.exits, [original, outer])
                self.assertEqual(shared.entries, len(shared.exits))
                self.assertFalse(sdk._displaced_clients)

    def test_sync_chained_replacement_retries_failed_exits_in_lifo_order(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport(fail_on=(1, 2))
                sdk = make_client(cls, transport=shared)
                middle = httpx2.Client(transport=shared)
                final = httpx2.Client(transport=shared)
                oldest, newest = ValueError("A"), ValueError("B")
                for replacement, error in ((middle, oldest), (final, newest)):
                    with self.assertRaises(ValueError):
                        with sdk:
                            sdk.set_httpx_client(replacement)
                            raise error
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    final.close()
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    sdk.close_displaced_clients()
                self.assertEqual(shared.attempts, [newest, newest])
                sdk.close_displaced_clients()
                sdk.close_displaced_clients()
                self.assertEqual(shared.exits, [newest, oldest])
                self.assertFalse(sdk._displaced_clients)

    def test_sync_chained_replacement_preserves_inherited_entry_order(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared)
                middle = httpx2.Client(transport=shared)
                final = httpx2.Client(transport=shared)
                oldest, between, newest = ValueError("A"), LookupError("C"), ValueError("B")
                with self.assertRaises(ValueError):
                    with sdk:
                        sdk.set_httpx_client(middle)
                        raise oldest
                with self.assertRaises(LookupError):
                    with final:
                        with self.assertRaises(ValueError):
                            with sdk:
                                sdk.set_httpx_client(final)
                                raise newest
                        self.assertEqual(shared.exits, [])
                        raise between
                self.assertEqual(shared.exits, [newest, between, oldest])
                self.assertFalse(sdk._displaced_clients)

    def test_sync_replacement_exits_new_context_before_inherited_exit(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.Client(transport=shared, mounts={"https://alias.test": shared})
                original, newer = ValueError("original"), LookupError("replacement")
                with self.assertRaises(ValueError), sdk:
                    sdk.set_httpx_client(replacement)
                    raise original
                with self.assertRaises(LookupError), sdk:
                    raise newer
                self.assertEqual(shared.exits, [newer, newer, original])

    def test_sync_replacement_closes_inherited_transport_once(self):
        shared = SingleCloseTransport()
        sdk = make_client(Client, transport=shared)
        replacement = httpx2.Client(transport=shared, mounts={"https://alias.test": shared})
        with sdk:
            sdk.set_httpx_client(replacement)
        replacement.close()
        self.assertEqual(shared.exits, [None])
        self.assertTrue(shared.closed)

    def test_sync_replacement_balances_shared_context_on_final_close(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared, mounts={"https://alias.test": shared})
                error = ValueError("body error")
                with httpx2.Client(base_url="https://example.test", transport=shared) as replacement:
                    with self.assertRaises(ValueError), sdk:
                        sdk.set_httpx_client(replacement)
                        raise error
                    self.assertEqual(shared.exits, [])
                    self.assertEqual(get_keys.sync_detailed(client=sdk).status_code, 204)
                self.assertEqual(shared.entries, 3)
                self.assertEqual(shared.exits, [error, error, None])

    def test_failed_mount_entry_preserves_transport_shared_with_mid_entry_replacement(self):
        class TrackedTransport(httpx2.BaseTransport):
            def __init__(self):
                self.closed = False

            def handle_request(self, request):
                if self.closed:
                    raise RuntimeError("transport is closed")
                return httpx2.Response(200, content=b'{"ok":true}')

            def close(self):
                self.closed = True

        shared = TrackedTransport()
        replacement = httpx2.Client(base_url="https://example.test", transport=shared)
        self.addCleanup(replacement.close)

        class ReplacingFailingMount(httpx2.BaseTransport):
            def __enter__(self):
                client.set_httpx_client(replacement)
                raise ValueError("mount boom")

        client = Client(
            base_url="https://example.test",
            httpx_args={"transport": shared, "mounts": {"https://m.test": ReplacingFailingMount()}},
        )
        with self.assertRaisesRegex(ValueError, "mount boom"):
            with client:
                self.fail("must fail entry")
        self.assertFalse(shared.closed)
        self.assertEqual(get_api_v1_admin_openapi_json.sync_detailed(client=client).status_code, 200)

    def test_manual_sync_client_closed_by_context_exit_is_not_silently_replaced(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                manual = httpx2.Client(base_url="https://manual.test", transport=CloseSensitiveTransport())
                sdk = make_client(cls).set_httpx_client(manual)
                with sdk:
                    pass
                self.assertTrue(manual.is_closed)
                with patch("busbar_admin.client.httpx2.Client", wraps=httpx2.Client) as construct:
                    with self.assertRaisesRegex(RuntimeError, "set_httpx_client"):
                        sdk.get_httpx_client()
                    with self.assertRaisesRegex(RuntimeError, "set_httpx_client"):
                        sdk._request({"method": "GET", "url": "/"})
                    with self.assertRaisesRegex(RuntimeError, "set_httpx_client"):
                        with sdk:
                            self.fail("context must not build a default client")
                    construct.assert_not_called()
                self.assertIsNone(sdk._client)
                with httpx2.Client(base_url="https://manual.test", transport=CloseSensitiveTransport()) as fresh:
                    sdk.set_httpx_client(fresh)
                    self.assertEqual(sdk._request({"method": "GET", "url": "/"}).status_code, 204)

    def test_claim_transport_close_tolerates_active_request_removed_mid_scan(self):
        from busbar_admin import client as client_module

        real_underlying = client_module._underlying_transports
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous):
                    sdk = make_client(cls)
                    if asynchronous:
                        closing = sdk.get_async_httpx_client()
                        others = [httpx2.AsyncClient(), httpx2.AsyncClient()]
                        active = sdk._active_async_requests
                        claim = sdk._claim_async_transport_close
                        for each in (closing, *others):
                            self.addCleanup(lambda c=each: asyncio.run(c.aclose()))
                    else:
                        closing = sdk.get_httpx_client()
                        others = [httpx2.Client(), httpx2.Client()]
                        active = sdk._active_sync_requests
                        claim = sdk._claim_sync_transport_close
                        for each in (closing, *others):
                            self.addCleanup(each.close)
                    for other in others:
                        active[other] = {object()}

                    def finalize_abandoned_request(client):
                        # Simulates a stream finalizer that drops its entry during the scan.
                        active.pop(others[1], None)
                        return real_underlying(client)

                    with patch.object(client_module, "_underlying_transports", side_effect=finalize_abandoned_request):
                        release = claim(closing, closing._transport)
                    self.assertIsNotNone(release)
                    release(False)
                    self.assertNotIn(others[1], active)


class AsyncClientContextOwnership(unittest.IsolatedAsyncioTestCase):
    async def test_manual_async_client_closed_by_context_exit_is_not_silently_replaced(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                manual = httpx2.AsyncClient(base_url="https://manual.test", transport=CloseSensitiveTransport())
                sdk = make_client(cls).set_async_httpx_client(manual)
                async with sdk:
                    pass
                self.assertTrue(manual.is_closed)
                with patch("busbar_admin.client.httpx2.AsyncClient", wraps=httpx2.AsyncClient) as construct:
                    with self.assertRaisesRegex(RuntimeError, "set_async_httpx_client"):
                        sdk.get_async_httpx_client()
                    with self.assertRaisesRegex(RuntimeError, "set_async_httpx_client"):
                        await sdk._async_request({"method": "GET", "url": "/"})
                    with self.assertRaisesRegex(RuntimeError, "set_async_httpx_client"):
                        async with sdk:
                            self.fail("context must not build a default client")
                    construct.assert_not_called()
                self.assertIsNone(sdk._async_client)
                async with httpx2.AsyncClient(base_url="https://manual.test", transport=CloseSensitiveTransport()) as fresh:
                    sdk.set_async_httpx_client(fresh)
                    self.assertEqual((await sdk._async_request({"method": "GET", "url": "/"})).status_code, 204)

    async def test_exiting_async_context_preserves_transport_shared_with_replacement(self):
        for cleanup in ("context_exit", "aclose_displaced_clients"):
            with self.subTest(cleanup=cleanup):

                class TrackedAsyncTransport(httpx2.AsyncBaseTransport):
                    def __init__(self):
                        self.closed = False

                    async def handle_async_request(self, request):
                        if self.closed:
                            raise RuntimeError("transport is closed")
                        return httpx2.Response(200, content=b'{"ok":true}')

                    async def aclose(self):
                        self.closed = True

                shared = TrackedAsyncTransport()
                replacement = httpx2.AsyncClient(base_url="https://example.test", transport=shared)
                self.addAsyncCleanup(replacement.aclose)
                client = Client(base_url="https://example.test", httpx_args={"transport": shared})
                if cleanup == "context_exit":
                    async with client:
                        client.set_async_httpx_client(replacement)
                else:
                    first = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                    self.assertEqual(first.status_code, 200)
                    original = client._async_client
                    client.set_async_httpx_client(replacement)
                    await client.aclose_displaced_clients()
                    self.assertTrue(original.is_closed)
                self.assertFalse(shared.closed)
                resp = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                self.assertEqual(resp.status_code, 200)

    async def test_completed_request_returns_response_when_displaced_close_fails(self):
        await self._assert_completed_response_after_close_failure(warnings_as_errors=False)

    async def test_completed_request_returns_response_when_displaced_close_warning_is_an_error(self):
        await self._assert_completed_response_after_close_failure(warnings_as_errors=True)

    async def _assert_completed_response_after_close_failure(self, *, warnings_as_errors):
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
                if warnings_as_errors:
                    with warnings.catch_warnings(), self.assertLogs("busbar_admin.client", level="WARNING") as logs:
                        warnings.simplefilter("error", ResourceWarning)
                        response = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                    self.assertEqual(len(logs.records), 1)
                    self.assertEqual(logs.records[0].getMessage(),
                                     "Failed to close displaced httpx client: close failed")
                else:
                    with self.assertWarnsRegex(ResourceWarning, "Failed to close displaced httpx client: close failed"):
                        response = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                closing.assert_awaited_once()
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, b'{"receipt":"completed"}')

    async def test_displaced_async_close_retries_only_unfinished_transports(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                async with httpx2.AsyncClient() as replacement:
                    primary = httpx2.AsyncBaseTransport()
                    mount = httpx2.AsyncBaseTransport()
                    client = make_client(cls, transport=primary, mounts={
                        "http://primary.test": primary, "http://mount.test": mount, "http://alias.test": mount,
                    })
                    original = client.get_async_httpx_client()
                    client.set_async_httpx_client(replacement)
                    close_error = OSError("primary close failed")
                    with (
                        patch.object(primary, "aclose", side_effect=[close_error, None]) as close_primary,
                        patch.object(mount, "aclose") as close_mount,
                        patch.object(original, "aclose", wraps=original.aclose) as close_client,
                    ):
                        with self.assertRaises(OSError) as first_attempt:
                            await client.aclose_displaced_clients()
                        self.assertIs(first_attempt.exception, close_error)
                        self.assertTrue(original.is_closed)
                        self.assertIn(original, client._displaced_async_clients)
                        close_primary.assert_awaited_once()
                        close_mount.assert_awaited_once()
                        await client.aclose_displaced_clients()
                        self.assertNotIn(original, client._displaced_async_clients)
                        self.assertEqual(close_primary.await_count, 2)
                        close_mount.assert_awaited_once()
                        close_client.assert_awaited_once()

    async def test_displaced_async_close_retries_after_cancellation(self):
        for cancel_primary in (True, False):
            with self.subTest(cancel_primary=cancel_primary):
                async with httpx2.AsyncClient() as replacement:
                    closing = asyncio.Event()
                    blocked = asyncio.Event()

                    async def cancel_first_attempt():
                        if not closing.is_set():
                            closing.set()
                            await blocked.wait()

                    primary = httpx2.AsyncBaseTransport()
                    first_mount = httpx2.AsyncBaseTransport()
                    later_mount = httpx2.AsyncBaseTransport()
                    client = make_client(Client, transport=primary, mounts={
                        "http://first.test": first_mount, "http://later.test": later_mount,
                    })
                    original = client.get_async_httpx_client()
                    client.set_async_httpx_client(replacement)
                    with (
                        patch.object(primary, "aclose", side_effect=cancel_first_attempt if cancel_primary else None)
                        as close_primary,
                        patch.object(first_mount, "aclose", side_effect=None if cancel_primary else cancel_first_attempt)
                        as close_first_mount,
                        patch.object(later_mount, "aclose") as close_later_mount,
                    ):
                        task = asyncio.create_task(client.aclose_displaced_clients())
                        try:
                            await asyncio.wait_for(closing.wait(), timeout=5)
                        finally:
                            task.cancel()
                            with self.assertRaises(asyncio.CancelledError):
                                await task
                        self.assertTrue(original.is_closed)
                        self.assertIn(original, client._displaced_async_clients)
                        close_later_mount.assert_not_awaited()
                        await client.aclose_displaced_clients()
                        self.assertNotIn(original, client._displaced_async_clients)
                        self.assertEqual(close_primary.await_count, 2 if cancel_primary else 1)
                        self.assertEqual(close_first_mount.await_count, 1 if cancel_primary else 2)
                        close_later_mount.assert_awaited_once()

    async def test_cancelled_request_cleanup_leaves_queued_clients_retryable(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                transport = CloseSensitiveTransport()
                client = make_client(cls, transport=transport)
                async with client:
                    stream = client._async_stream_request({"method": "GET", "url": "/"})
                    await stream.__aenter__()
                # Queue a second owner without entering the active stream's transport.
                queued = client.get_async_httpx_client()
                replacement = httpx2.AsyncClient(transport=CloseSensitiveTransport())
                self.addAsyncCleanup(replacement.aclose)
                client.set_async_httpx_client(replacement)
                self.assertIn(queued, client._displaced_async_clients)

                with patch.object(transport, "__aexit__", side_effect=asyncio.CancelledError):
                    with self.assertRaises(asyncio.CancelledError):
                        await stream.__aexit__(None, None, None)

                await client.aclose_displaced_clients()
                self.assertNotIn(queued, client._displaced_async_clients)

    async def test_async_context_exit_preserves_first_error_and_retries_unfinished_transports(self):
        for cls in (Client, AuthenticatedClient):
            for cancelled in (False, True):
                with self.subTest(client=cls.__name__, cancelled=cancelled):
                    primary, mount, later = (httpx2.AsyncBaseTransport() for _ in range(3))
                    client = make_client(cls, transport=primary, mounts={
                        "http://first.test": mount, "http://last.test": later, "http://alias.test": later,
                    })
                    first_error = asyncio.CancelledError() if cancelled else OSError("primary context exit failed")
                    with (
                        patch.object(primary, "__aexit__", side_effect=first_error),
                        patch.object(primary, "aclose") as close_primary,
                        patch.object(mount, "__aexit__", side_effect=OSError("mount exit failed")) as exit_mount,
                        patch.object(later, "__aexit__") as exit_later,
                        patch.object(mount, "aclose") as close_mount,
                        patch.object(later, "aclose") as close_later,
                    ):
                        with self.assertRaises(type(first_error)) as raised:
                            async with client:
                                pass
                        self.assertIs(raised.exception, first_error)
                        close_primary.assert_not_awaited()
                        exit_mount.assert_awaited_once_with(None, None, None)
                        self.assertEqual(exit_later.await_args_list, [call(None, None, None), call(None, None, None)])
                        close_mount.assert_not_awaited()
                        close_later.assert_not_awaited()
                        async with httpx2.AsyncClient() as replacement:
                            client.set_async_httpx_client(replacement)
                            await client.aclose_displaced_clients()
                        close_primary.assert_awaited_once()
                        close_mount.assert_awaited_once()
                        close_later.assert_not_awaited()

    async def test_async_context_retires_client_after_mount_entry_failure(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                primary = UnhashableTransport()
                mount = CloseSensitiveTransport()
                client = make_client(cls, transport=primary, mounts={"http://mount.test": mount})
                original = client.get_async_httpx_client()
                entry_error = ValueError("mount enter failed")
                with (
                    patch.object(primary, "__aenter__", return_value=primary) as enter_primary,
                    patch.object(primary, "aclose", wraps=primary.aclose) as close_primary,
                    patch.object(mount, "__aenter__", side_effect=entry_error),
                    patch.object(mount, "aclose", wraps=mount.aclose) as close_mount,
                ):
                    with self.assertRaises(ValueError) as raised:
                        async with client:
                            self.fail("context should fail to enter")
                    self.assertIs(raised.exception, entry_error)
                    self.assertTrue(original.is_closed)
                    enter_primary.assert_awaited_once()
                    close_primary.assert_awaited_once()
                    close_mount.assert_awaited_once()
                    self.assertTrue(primary.closed)
                    self.assertTrue(mount.closed)
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_async_httpx_client()
                    client._httpx_args["transport"] = CloseSensitiveTransport()
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_async_httpx_client()
                    client._httpx_args["mounts"] = {"http://mount.test": CloseSensitiveTransport()}
                    client._httpx_args["transport"] = primary
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        client.get_async_httpx_client()
                    replacement = UnhashableTransport()
                    self.assertEqual(primary, replacement)
                    client._httpx_args["transport"] = replacement
                    async with client:
                        recovered = client.get_async_httpx_client()
                        self.assertIsNot(recovered, original)
                        self.assertEqual((await recovered.get("/")).status_code, 204)
                        self.assertEqual((await recovered.get("http://mount.test")).status_code, 204)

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
                    if cleanup == "next_context":
                        self.assertIsNone(client._async_client)
                        self.assertTrue(replacement.is_closed)
                    else:
                        self.assertIs(client.get_async_httpx_client(), replacement)
                        self.assertFalse(replacement.is_closed)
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

    async def test_cannot_install_replacement_sharing_closing_or_closed_async_transport(self):
        started = asyncio.Event()
        release = asyncio.Event()
        self.addCleanup(release.set)

        class BlockingAsyncTransport(httpx2.AsyncBaseTransport):
            def __init__(self):
                self.closed = False

            async def handle_async_request(self, request):
                if self.closed:
                    raise OSError("transport is closed")
                return httpx2.Response(200, content=b"{}")

            async def aclose(self):
                started.set()
                await release.wait()
                self.closed = True

        shared = BlockingAsyncTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": shared})
        original = client.get_async_httpx_client()
        other = httpx2.AsyncClient(base_url="https://example.test", transport=httpx2.MockTransport(lambda r: httpx2.Response(200, content=b"{}")))
        self.addAsyncCleanup(other.aclose)
        client.set_async_httpx_client(other)

        closing_task = asyncio.create_task(client.aclose_displaced_clients())
        await asyncio.wait_for(started.wait(), timeout=5)

        mid_close_replacement = httpx2.AsyncClient(base_url="https://example.test", transport=shared)
        self.addAsyncCleanup(mid_close_replacement.aclose)
        with self.assertRaisesRegex(RuntimeError, "^Cannot install a closed or closing httpx client$"):
            client.set_async_httpx_client(mid_close_replacement)
        self.assertIs(client.get_async_httpx_client(), other)

        release.set()
        await closing_task
        self.assertTrue(shared.closed)
        self.assertTrue(original.is_closed)

        post_close_replacement = httpx2.AsyncClient(base_url="https://example.test", transport=shared)
        self.addAsyncCleanup(post_close_replacement.aclose)
        with self.assertRaisesRegex(RuntimeError, "^Cannot install a closed or closing httpx client$"):
            client.set_async_httpx_client(post_close_replacement)

    def test_cannot_install_replacement_sharing_closing_or_closed_sync_transport(self):
        reentrant_rejected = False

        class ReentrantSyncTransport(httpx2.BaseTransport):
            def __init__(self):
                self.closed = False
                self.sdk_client = None

            def handle_request(self, request):
                if self.closed:
                    raise OSError("transport is closed")
                return httpx2.Response(200, content=b"{}")

            def close(self):
                nonlocal reentrant_rejected
                mid_replacement = httpx2.Client(base_url="https://example.test", transport=self)
                try:
                    try:
                        self.sdk_client.set_httpx_client(mid_replacement)
                    except RuntimeError as exc:
                        reentrant_rejected = str(exc) == "Cannot install a closed or closing httpx client"
                finally:
                    mid_replacement._transport = None
                self.closed = True

        shared = ReentrantSyncTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": shared})
        shared.sdk_client = client
        client.get_httpx_client()
        other = httpx2.Client(base_url="https://example.test", transport=httpx2.MockTransport(lambda r: httpx2.Response(200, content=b"{}")))
        self.addCleanup(other.close)
        client.set_httpx_client(other)
        self.assertTrue(reentrant_rejected)
        self.assertTrue(shared.closed)

        post_replacement = httpx2.Client(base_url="https://example.test", transport=shared)
        self.addCleanup(post_replacement.close)
        with self.assertRaisesRegex(RuntimeError, "^Cannot install a closed or closing httpx client$"):
            client.set_httpx_client(post_replacement)

    def test_sync_context_preserves_body_error_when_active_close_fails(self):
        class BodyError(Exception):
            pass

        class FailingCloseTransport(httpx2.BaseTransport):
            def handle_request(self, request):
                return httpx2.Response(200)

            def __exit__(self, *args):
                raise close_error

        body_error = BodyError("body failed")
        close_error = OSError("active close failed")
        client = Client(base_url="https://example.test", httpx_args={"transport": FailingCloseTransport()})
        with self.assertRaises(BodyError) as raised:
            with client:
                raise body_error
        self.assertIs(raised.exception, body_error)
        self.assertIs(raised.exception.__cause__, close_error)

    async def test_async_context_preserves_body_error_when_active_close_fails(self):
        class BodyError(Exception):
            pass

        class FailingAsyncCloseTransport(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aexit__(self, *args):
                raise close_error

        body_error = BodyError("body failed")
        close_error = OSError("active async close failed")
        client = Client(base_url="https://example.test", httpx_args={"transport": FailingAsyncCloseTransport()})
        with self.assertRaises(BodyError) as raised:
            async with client:
                raise body_error
        self.assertIs(raised.exception, body_error)
        self.assertIs(raised.exception.__cause__, close_error)

    async def test_async_context_propagates_cancellation_during_displaced_close(self):
        started = asyncio.Event()

        class BlockingCloseTransport(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def aclose(self):
                started.set()
                await asyncio.Future()

        client = Client(base_url="https://example.test", httpx_args={"transport": BlockingCloseTransport()})
        client.get_async_httpx_client()
        replacement = httpx2.AsyncClient(transport=httpx2.MockTransport(lambda r: httpx2.Response(200)))
        self.addAsyncCleanup(replacement.aclose)
        client.set_async_httpx_client(replacement)

        async def run():
            async with client:
                raise ValueError("body failed")

        task = asyncio.create_task(run())
        await asyncio.wait_for(started.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task

    async def test_requests_cannot_dispatch_during_async_context_entry(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                entering = asyncio.Event()
                release = asyncio.Event()

                class BlockingFailingMount(httpx2.AsyncBaseTransport):
                    async def __aenter__(self):
                        entering.set()
                        await release.wait()
                        raise OSError("mount entry failed")

                primary = SharedContextTransport()
                sdk = make_client(cls, transport=primary, mounts={"https://m.test": BlockingFailingMount()})
                pending = asyncio.create_task(sdk.__aenter__())
                try:
                    await asyncio.wait_for(entering.wait(), timeout=5)
                    with self.assertRaisesRegex(RuntimeError, "enter"):
                        await get_keys.asyncio_detailed(client=sdk)
                    self.assertFalse(sdk._active_async_requests)
                finally:
                    release.set()
                    with self.assertRaisesRegex(OSError, "mount entry failed") as raised:
                        await asyncio.wait_for(pending, timeout=5)
                self.assertEqual(primary.exits, [raised.exception])

    async def test_async_replacement_cannot_enter_shared_mount_before_displaced_dispatch(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                replacement = httpx2.AsyncClient(transport=CloseSensitiveTransport(), mounts={"https://m.test": shared})
                self.addAsyncCleanup(replacement.aclose)

                async def before_dispatch(request):
                    sdk.set_async_httpx_client(replacement)
                    with self.assertRaisesRegex(RuntimeError, "requests are active"):
                        async with sdk:
                            self.fail("cannot enter during the displaced request")
                    self.assertEqual(shared.entries, 0)

                sdk = make_client(cls, transport=shared, event_hooks={"request": [before_dispatch]})
                self.assertEqual((await get_keys.asyncio_detailed(client=sdk)).status_code, 204)
                async with sdk:
                    self.assertEqual(shared.entries, 1)

    async def test_async_replacement_close_keeps_failed_deferred_exit_retryable(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport()
                later = SharedContextTransport()
                sdk = make_client(cls, transport=shared, mounts={"https://alias.test": shared, "https://m.test": later})
                replacement = httpx2.AsyncClient(transport=shared, mounts={"https://m.test": later})
                error = ValueError("original")
                with self.assertRaises(ValueError):
                    async with sdk:
                        sdk.set_async_httpx_client(replacement)
                        raise error
                await sdk.aclose_displaced_clients()
                self.assertEqual(shared.attempts, [])
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    await replacement.aclose()
                self.assertTrue(replacement.is_closed)
                self.assertEqual(later.exits, [])
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual(shared.attempts, [error, error, error])
                self.assertEqual(shared.exits, [error, error])
                self.assertEqual(later.exits, [error])

    async def test_async_primary_close_failure_returns_all_unvisited_mount_exits(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = CloseSensitiveTransport()
                replacement = httpx2.AsyncClient(transport=primary, mounts=mounts)
                original = ValueError("original")
                with self.assertRaises(ValueError):
                    async with sdk:
                        sdk.set_async_httpx_client(replacement)
                        raise original
                with patch.object(primary, "close", side_effect=OSError("primary failed")):
                    with self.assertRaisesRegex(OSError, "primary failed"):
                        await replacement.aclose()
                self.assertTrue(replacement.is_closed)
                self.assertEqual((first.exits, second.exits), ([], []))
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual((first.exits, second.exits), ([original], [original]))
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_replacement_exit_failure_recovers_unvisited_shared_mounts(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = RetryExitTransport(fail_on=(1,))
                replacement = httpx2.AsyncClient(transport=primary, mounts=mounts)
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    async with replacement:
                        with self.assertRaises(ValueError):
                            async with sdk:
                                sdk.set_async_httpx_client(replacement)
                                raise original
                        raise outer
                self.assertTrue(replacement.is_closed)
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual(first.exits, [original, outer])
                self.assertEqual(second.exits, [original, outer])
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_other_sdk_primary_failure_retries_inherited_mounts(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                first, second = SharedContextTransport(), SharedContextTransport()
                mounts = {"https://one.test": first, "https://two.test": second}
                sdk = make_client(cls, transport=CloseSensitiveTransport(), mounts=mounts)
                primary = RetryExitTransport(fail_on=(1,))
                other = make_client(cls, transport=primary, mounts=mounts)
                replacement = other.get_async_httpx_client()
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    async with replacement:
                        with self.assertRaises(ValueError):
                            async with sdk:
                                sdk.set_async_httpx_client(replacement)
                                raise original
                        raise outer
                self.assertTrue(replacement.is_closed)
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual(first.exits, [original, outer])
                self.assertEqual(second.exits, [original, outer])
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_preentered_final_replacement_exits_after_both_inherited_contexts(self):
        for cls in (Client, AuthenticatedClient):
            for alias in (False, True):
                with self.subTest(client=cls.__name__, alias=alias):
                    shared = SharedContextTransport()
                    sdk = make_client(cls, transport=shared)
                    middle = httpx2.AsyncClient(transport=shared)
                    mounts = {"https://alias.test": shared} if alias else {}
                    final = httpx2.AsyncClient(transport=shared, mounts=mounts)
                    first, second, outer = ValueError("A"), ValueError("B"), LookupError("C")
                    with self.assertRaises(LookupError):
                        async with final:
                            for replacement, error in ((middle, first), (final, second)):
                                with self.assertRaises(ValueError):
                                    async with sdk:
                                        sdk.set_async_httpx_client(replacement)
                                        raise error
                            self.assertEqual(shared.exits, [])
                            raise outer
                    self.assertEqual(shared.exits, [second, first] + [outer] * (1 + alias))
                    self.assertFalse(sdk._displaced_async_clients)

    async def test_async_failed_deferred_exit_preserves_caller_managed_exit(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport(fail_on=(1, 2))
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.AsyncClient(transport=shared)
                original, outer = ValueError("original"), LookupError("replacement")
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    async with replacement:
                        with self.assertRaises(ValueError):
                            async with sdk:
                                sdk.set_async_httpx_client(replacement)
                                raise original
                        raise outer
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    await sdk.aclose_displaced_clients()
                self.assertEqual(shared.attempts, [original, original])
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual(shared.exits, [original, outer])
                self.assertEqual(shared.entries, len(shared.exits))
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_chained_replacement_retries_failed_exits_in_lifo_order(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = RetryExitTransport(fail_on=(1, 2))
                sdk = make_client(cls, transport=shared)
                middle = httpx2.AsyncClient(transport=shared)
                final = httpx2.AsyncClient(transport=shared)
                oldest, newest = ValueError("A"), ValueError("B")
                for replacement, error in ((middle, oldest), (final, newest)):
                    with self.assertRaises(ValueError):
                        async with sdk:
                            sdk.set_async_httpx_client(replacement)
                            raise error
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    await final.aclose()
                with self.assertRaisesRegex(OSError, "temporary exit failure"):
                    await sdk.aclose_displaced_clients()
                self.assertEqual(shared.attempts, [newest, newest])
                await sdk.aclose_displaced_clients()
                await sdk.aclose_displaced_clients()
                self.assertEqual(shared.exits, [newest, oldest])
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_chained_replacement_preserves_inherited_entry_order(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared)
                middle = httpx2.AsyncClient(transport=shared)
                final = httpx2.AsyncClient(transport=shared)
                oldest, between, newest = ValueError("A"), LookupError("C"), ValueError("B")
                with self.assertRaises(ValueError):
                    async with sdk:
                        sdk.set_async_httpx_client(middle)
                        raise oldest
                with self.assertRaises(LookupError):
                    async with final:
                        with self.assertRaises(ValueError):
                            async with sdk:
                                sdk.set_async_httpx_client(final)
                                raise newest
                        self.assertEqual(shared.exits, [])
                        raise between
                self.assertEqual(shared.exits, [newest, between, oldest])
                self.assertFalse(sdk._displaced_async_clients)

    async def test_async_replacement_exits_new_context_before_inherited_exit(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.AsyncClient(transport=shared, mounts={"https://alias.test": shared})
                original, newer = ValueError("original"), LookupError("replacement")
                with self.assertRaises(ValueError):
                    async with sdk:
                        sdk.set_async_httpx_client(replacement)
                        raise original
                with self.assertRaises(LookupError):
                    async with sdk:
                        raise newer
                self.assertEqual(shared.exits, [newer, newer, original])

    async def test_async_replacement_closes_inherited_transport_once(self):
        shared = SingleCloseTransport()
        sdk = make_client(Client, transport=shared)
        replacement = httpx2.AsyncClient(transport=shared, mounts={"https://alias.test": shared})
        async with sdk:
            sdk.set_async_httpx_client(replacement)
        await replacement.aclose()
        self.assertEqual(shared.exits, [None])
        self.assertTrue(shared.closed)

    async def test_async_replacement_balances_shared_context_on_final_close(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SharedContextTransport()
                sdk = make_client(cls, transport=shared, mounts={"https://alias.test": shared})
                replacement = httpx2.AsyncClient(base_url="https://example.test", transport=shared)
                try:
                    async with sdk:
                        sdk.set_async_httpx_client(replacement)
                    self.assertEqual(shared.exits, [])
                    self.assertEqual((await get_keys.asyncio_detailed(client=sdk)).status_code, 204)
                finally:
                    await replacement.aclose()
                self.assertEqual(shared.entries, 2)
                self.assertEqual(shared.exits, [None, None])

    def test_reentering_context_while_displaced_stream_is_open_does_not_close_shared_transport_sync(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                class LeaseStreamTransport(httpx2.BaseTransport):
                    def __init__(self):
                        self.closed = False
                        self.exits = 0

                    def handle_request(self, request):
                        class TwoChunkStream(httpx2.SyncByteStream):
                            def __init__(self, outer):
                                self.outer = outer

                            def __iter__(self):
                                yield b"data: first\n\n"
                                if self.outer.closed:
                                    raise AssertionError("transport closed while displaced stream was open")
                                yield b"data: second\n\n"

                        return httpx2.Response(
                            200,
                            headers={"content-type": "text/event-stream"},
                            stream=TwoChunkStream(self),
                        )

                    def __exit__(self, *args):
                        self.exits += 1
                        self.closed = True

                    def close(self):
                        self.closed = True

                transport = LeaseStreamTransport()
                sdk = make_client(cls, transport=transport)
                with sdk:
                    stream_cm = get_audit_stream.stream_sync(client=sdk)
                    events = stream_cm.__enter__()
                    self.assertEqual(next(events), "data: first\n\n")
                self.assertFalse(transport.closed)
                with self.assertRaisesRegex(RuntimeError, "requests are active"), sdk:
                    self.fail("cannot re-enter a transport with an open stream")
                self.assertFalse(transport.closed)
                self.assertEqual(next(events), "data: second\n\n")
                stream_cm.__exit__(None, None, None)
                self.assertTrue(transport.closed)

    def test_lazy_get_client_refuses_closed_or_closing_sync_transport(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                closed_transport = CloseSensitiveTransport()
                sdk = make_client(cls, transport=closed_transport)
                with sdk:
                    pass
                self.assertTrue(closed_transport.closed)
                with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                    sdk.get_httpx_client()

                in_close = False
                reentrant_error = None

                class ClosingTransport(httpx2.BaseTransport):
                    def close(self):
                        nonlocal in_close, reentrant_error
                        in_close = True
                        try:
                            sdk2.get_httpx_client()
                        except RuntimeError as exc:
                            reentrant_error = exc

                closing_transport = ClosingTransport()
                sdk2 = make_client(cls, transport=closing_transport)
                with sdk2:
                    pass
                self.assertTrue(in_close)
                self.assertIsNotNone(reentrant_error)
                self.assertIn("closed or closing", str(reentrant_error))

    def test_manual_sync_client_exit_defers_close_until_request_finishes_and_unpublishes(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                started = threading.Event()
                release = threading.Event()

                class LeaseTransport(httpx2.BaseTransport):
                    def __init__(self):
                        self.exited = False

                    def handle_request(self, request):
                        started.set()
                        if not release.wait(5):
                            raise RuntimeError("request not released")
                        if self.exited:
                            raise RuntimeError("manual transport exited while request was active")
                        return httpx2.Response(200, content=b"{}")

                    def __enter__(self):
                        return self

                    def __exit__(self, *args):
                        self.exited = True

                transport = LeaseTransport()
                manual = httpx2.Client(base_url="https://example.test", transport=transport)
                sdk = make_client(cls).set_httpx_client(manual)
                with ThreadPoolExecutor(max_workers=1) as pool:
                    try:
                        with sdk:
                            pending = pool.submit(sdk._request, {"method": "GET", "url": "/"})
                            self.assertTrue(started.wait(5))
                        self.assertFalse(transport.exited)
                        self.assertFalse(manual.is_closed)
                        self.assertIsNone(sdk._client)
                    finally:
                        release.set()
                    self.assertEqual(pending.result(timeout=5).status_code, 200)
                self.assertTrue(transport.exited)
                self.assertTrue(manual.is_closed)

    def test_abandoned_stream_gc_under_sync_client_lock_does_not_deadlock(self):
        import gc

        class CyclicTransport(httpx2.BaseTransport):
            def handle_request(self, request):
                class OneChunk(httpx2.SyncByteStream):
                    def __iter__(self):
                        yield b"data: hello\n\n"
                        yield b"data: world\n\n"

                return httpx2.Response(
                    200,
                    headers={"content-type": "text/event-stream"},
                    stream=OneChunk(),
                )

        sdk = Client(base_url="https://example.test", httpx_args={"transport": CyclicTransport()})
        with sdk:
            def abandon():
                cm = get_audit_stream.stream_sync(client=sdk)
                events = cm.__enter__()
                self.assertEqual(next(events), "data: hello\n\n")
                # Reference cycle keeps generator alive until cyclic GC runs.
                cycle = []
                cycle.append((cm, events, cycle))

            abandon()
            with sdk._sync_client_lock:
                gc.collect()
            self.assertFalse(sdk._active_sync_requests)

    async def test_cancelled_unwind_after_mount_entry_failure_resets_context_slot(self):
        unwinding = asyncio.Event()

        class BlockingUnwindPrimary(httpx2.AsyncBaseTransport):
            def __init__(self):
                self.first = True

            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aenter__(self):
                return self

            async def __aexit__(self, *args):
                if self.first:
                    self.first = False
                    unwinding.set()
                    await asyncio.Future()

        class FailingMount(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aenter__(self):
                raise OSError("mount entry failed")

        client = Client(
            base_url="https://example.test",
            httpx_args={"transport": BlockingUnwindPrimary(), "mounts": {"https://m.test": FailingMount()}},
        )

        async def enter():
            async with client:
                pass

        task = asyncio.create_task(enter())
        await asyncio.wait_for(unwinding.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task

        replacement = httpx2.AsyncClient(transport=httpx2.MockTransport(lambda r: httpx2.Response(200)))
        self.addAsyncCleanup(replacement.aclose)
        client.set_async_httpx_client(replacement)
        async with client:
            self.assertIs(client.get_async_httpx_client(), replacement)

    async def test_async_context_exit_propagates_cancellation_after_earlier_transport_error(self):
        primary_err = OSError("primary exit failed")
        mount_started = asyncio.Event()

        class FailingPrimary(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aexit__(self, *args):
                raise primary_err

        class BlockingMount(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aexit__(self, *args):
                mount_started.set()
                await asyncio.Future()

        client = Client(
            base_url="https://example.test",
            httpx_args={"transport": FailingPrimary(), "mounts": {"https://m.test": BlockingMount()}},
        )

        async def run():
            async with client:
                pass

        task = asyncio.create_task(run())
        await asyncio.wait_for(mount_started.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError) as raised:
            await task
        self.assertIs(raised.exception.__cause__, primary_err)

    def test_replacing_sync_client_after_context_exit_does_not_close_transport_twice(self):
        class SingleCloseTransport(httpx2.BaseTransport):
            def __init__(self):
                self.closes = 0

            def handle_request(self, request):
                return httpx2.Response(200)

            def __exit__(self, *args):
                self.closes += 1

            def close(self):
                self.closes += 1
                if self.closes > 1:
                    raise RuntimeError("transport closed twice")

        transport = SingleCloseTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": transport})
        with client:
            pass
        self.assertEqual(transport.closes, 1)
        replacement = httpx2.Client(transport=httpx2.MockTransport(lambda r: httpx2.Response(200)))
        self.addCleanup(replacement.close)
        client.set_httpx_client(replacement)
        self.assertEqual(transport.closes, 1)

    async def test_replacing_async_client_after_context_exit_does_not_close_transport_twice(self):
        class SingleCloseAsyncTransport(httpx2.AsyncBaseTransport):
            def __init__(self):
                self.closes = 0

            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aexit__(self, *args):
                self.closes += 1

            async def aclose(self):
                self.closes += 1
                if self.closes > 1:
                    raise RuntimeError("async transport closed twice")

        transport = SingleCloseAsyncTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": transport})
        async with client:
            pass
        self.assertEqual(transport.closes, 1)
        replacement = httpx2.AsyncClient(transport=httpx2.MockTransport(lambda r: httpx2.Response(200)))
        self.addAsyncCleanup(replacement.aclose)
        client.set_async_httpx_client(replacement)
        await client.aclose_displaced_clients()
        self.assertEqual(transport.closes, 1)

    def test_retrying_failed_sync_context_exit_calls_custom_transport_exit(self):
        seen_exc = []

        class LeaseTransport(httpx2.BaseTransport):
            def __init__(self):
                self.entered = 0
                self.exits = 0
                self.fail_first = True

            def handle_request(self, request):
                return httpx2.Response(200)

            def __enter__(self):
                self.entered += 1
                return self

            def __exit__(self, exc_type, exc_val, exc_tb):
                seen_exc.append((exc_type, exc_val))
                if self.fail_first:
                    self.fail_first = False
                    raise OSError("temporary exit failure")
                self.exits += 1

        body_err = ValueError("body failed")
        transport = LeaseTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": transport})
        with self.assertRaises(ValueError):
            with client:
                raise body_err
        self.assertEqual((transport.entered, transport.exits), (1, 0))
        client.close_displaced_clients()
        self.assertEqual((transport.entered, transport.exits), (1, 1))
        self.assertEqual(seen_exc, [(ValueError, body_err), (ValueError, body_err)])

    async def test_retrying_failed_async_context_exit_calls_custom_transport_aexit(self):
        seen_exc = []

        class AsyncLeaseTransport(httpx2.AsyncBaseTransport):
            def __init__(self):
                self.entered = 0
                self.exits = 0
                self.fail_first = True

            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aenter__(self):
                self.entered += 1
                return self

            async def __aexit__(self, exc_type, exc_val, exc_tb):
                seen_exc.append((exc_type, exc_val))
                if self.fail_first:
                    self.fail_first = False
                    raise OSError("temporary async exit failure")
                self.exits += 1

        body_err = ValueError("body failed")
        transport = AsyncLeaseTransport()
        client = Client(base_url="https://example.test", httpx_args={"transport": transport})
        with self.assertRaises(ValueError):
            async with client:
                raise body_err
        self.assertEqual((transport.entered, transport.exits), (1, 0))
        await client.aclose_displaced_clients()
        self.assertEqual((transport.entered, transport.exits), (1, 1))
        self.assertEqual(seen_exc, [(ValueError, body_err), (ValueError, body_err)])

    async def test_failed_entry_unwind_retry_calls_custom_transport_aexit(self):
        unwinding = asyncio.Event()
        exited = []

        class LeasePrimary(httpx2.AsyncBaseTransport):
            def __init__(self):
                self.attempt = 0
                self.plain_closed = False

            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aenter__(self):
                return self

            async def aclose(self):
                self.plain_closed = True

            async def __aexit__(self, exc_type, exc_val, exc_tb):
                if self.plain_closed:
                    raise RuntimeError("plain aclose ran before custom __aexit__")
                self.attempt += 1
                if self.attempt == 1:
                    unwinding.set()
                    await asyncio.Future()
                if self.attempt == 2:
                    raise OSError("transient retry failure")
                exited.append((exc_type, exc_val))

        mount_err = OSError("mount entry failed")

        class FailingMount(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx2.Response(200)

            async def __aenter__(self):
                raise mount_err

        primary = LeasePrimary()
        client = Client(
            base_url="https://example.test",
            httpx_args={"transport": primary, "mounts": {"https://m.test": FailingMount()}},
        )

        async def enter():
            async with client:
                pass

        task = asyncio.create_task(enter())
        await asyncio.wait_for(unwinding.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertEqual(exited, [])
        with self.assertRaisesRegex(OSError, "transient retry failure"):
            await client.aclose_displaced_clients()
        self.assertFalse(primary.plain_closed)
        self.assertEqual(exited, [])
        await client.aclose_displaced_clients()
        self.assertFalse(primary.plain_closed)
        self.assertEqual(exited, [(OSError, mount_err)])

    async def test_reentering_context_while_displaced_stream_is_open_does_not_close_shared_transport_async(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                class LeaseAsyncStreamTransport(httpx2.AsyncBaseTransport):
                    def __init__(self):
                        self.closed = False

                    async def handle_async_request(self, request):
                        class TwoChunkAsyncStream(httpx2.AsyncByteStream):
                            def __init__(self, outer):
                                self.outer = outer

                            async def __aiter__(self):
                                yield b"data: first\n\n"
                                if self.outer.closed:
                                    raise AssertionError("async transport closed while displaced stream was open")
                                yield b"data: second\n\n"

                        return httpx2.Response(
                            200,
                            headers={"content-type": "text/event-stream"},
                            stream=TwoChunkAsyncStream(self),
                        )

                    async def __aexit__(self, *args):
                        self.closed = True

                    async def aclose(self):
                        self.closed = True

                transport = LeaseAsyncStreamTransport()
                sdk = make_client(cls, transport=transport)
                async with sdk:
                    stream_cm = get_audit_stream.stream_asyncio(client=sdk)
                    events = await stream_cm.__aenter__()
                    self.assertEqual(await anext(events), "data: first\n\n")
                self.assertFalse(transport.closed)
                with self.assertRaisesRegex(RuntimeError, "requests are active"):
                    async with sdk:
                        self.fail("cannot re-enter a transport with an open stream")
                self.assertFalse(transport.closed)
                self.assertEqual(await anext(events), "data: second\n\n")
                await stream_cm.__aexit__(None, None, None)
                self.assertTrue(transport.closed)

    async def test_async_reentry_rejected_before_mount_entry_with_displaced_stream(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                primary = ExitTrackingStreamTransport()
                mount = CloseSensitiveTransport()
                sdk = make_client(cls, transport=primary, mounts={"https://mount.test": mount})
                entry_error = ValueError("mount enter failed")
                async with sdk:
                    stream = get_audit_stream.stream_asyncio(client=sdk)
                    events = await stream.__aenter__()
                try:
                    with patch.object(mount, "__aenter__", side_effect=entry_error) as enter:
                        with self.assertRaisesRegex(RuntimeError, "requests are active"):
                            async with sdk:
                                self.fail("context should fail to enter")
                    enter.assert_not_called()
                    self.assertFalse(primary.closed)
                    self.assertEqual(await anext(events), "data: ok\n\n")
                finally:
                    await stream.__aexit__(None, None, None)
                self.assertEqual(primary.exits, [None])

    async def test_lazy_get_client_refuses_closed_or_closing_async_transport(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                closed_transport = CloseSensitiveTransport()
                sdk = make_client(cls, transport=closed_transport)
                async with sdk:
                    pass
                self.assertTrue(closed_transport.closed)
                with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                    sdk.get_async_httpx_client()

                started = asyncio.Event()
                release = asyncio.Event()
                self.addCleanup(release.set)

                class BlockingCloseAsyncTransport(httpx2.AsyncBaseTransport):
                    async def aclose(self):
                        started.set()
                        await release.wait()

                shared = BlockingCloseAsyncTransport()
                sdk2 = make_client(cls, transport=shared)
                sdk2.get_async_httpx_client()
                other = httpx2.AsyncClient(base_url="https://example.test")
                self.addAsyncCleanup(other.aclose)
                sdk2.set_async_httpx_client(other)
                closing_task = asyncio.create_task(sdk2.aclose_displaced_clients())
                await asyncio.wait_for(started.wait(), timeout=5)
                sdk2._async_client = None
                try:
                    with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                        sdk2.get_async_httpx_client()
                finally:
                    release.set()
                    await closing_task

    async def test_manual_async_client_exit_defers_close_until_request_finishes_and_unpublishes(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                started = asyncio.Event()
                release = asyncio.Event()

                class LeaseAsyncTransport(httpx2.AsyncBaseTransport):
                    def __init__(self):
                        self.exited = False

                    async def handle_async_request(self, request):
                        started.set()
                        await release.wait()
                        if self.exited:
                            raise RuntimeError("manual async transport exited while request was active")
                        return httpx2.Response(200, content=b"{}")

                    async def __aenter__(self):
                        return self

                    async def __aexit__(self, *args):
                        self.exited = True

                transport = LeaseAsyncTransport()
                manual = httpx2.AsyncClient(base_url="https://example.test", transport=transport)
                sdk = make_client(cls).set_async_httpx_client(manual)
                try:
                    async with sdk:
                        req_task = asyncio.create_task(sdk._async_request({"method": "GET", "url": "/"}))
                        await asyncio.wait_for(started.wait(), timeout=5)
                    self.assertFalse(transport.exited)
                    self.assertFalse(manual.is_closed)
                    self.assertIsNone(sdk._async_client)
                finally:
                    release.set()
                self.assertEqual((await asyncio.wait_for(req_task, timeout=5)).status_code, 200)
                self.assertTrue(transport.exited)
                self.assertTrue(manual.is_closed)


class FailedReplacementEntry(unittest.IsolatedAsyncioTestCase):
    def test_transport_lock_allows_same_thread_finalization(self):
        from busbar_admin.client import _TRANSPORT_LOCK

        with _TRANSPORT_LOCK:
            self.assertTrue(_TRANSPORT_LOCK.acquire(blocking=False))
            _TRANSPORT_LOCK.release()

    def test_failed_primary_exit_before_shared_mount_transfer(self):
        from busbar_admin import client as module

        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__), ThreadPoolExecutor(1) as pool:
                shared, primary = SharedContextTransport(), SharedContextTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.Client(transport=primary, mounts={"https://m.test": shared})
                replacement.__enter__()
                transfer = module._transfer_exit

                def fail_before_transfer(*args):
                    with patch.object(primary, "__exit__", side_effect=OSError("primary failed")):
                        with self.assertRaisesRegex(OSError, "primary failed"):
                            pool.submit(replacement.__exit__, None, None, None).result(timeout=5)
                    return transfer(*args)

                with patch.object(module, "_transfer_exit", fail_before_transfer):
                    with sdk:
                        sdk.set_httpx_client(replacement)
                sdk.close_displaced_clients()
                self.assertEqual(shared.exits, [None])
                self.assertFalse(sdk._displaced_clients)

    def test_failed_primary_close_before_shared_mount_transfer(self):
        from busbar_admin import client as module

        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__), ThreadPoolExecutor(1) as pool:
                shared, primary = SharedContextTransport(), CloseSensitiveTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.Client(transport=primary, mounts={"https://m.test": shared})
                transfer = module._transfer_exit

                def fail_before_transfer(*args):
                    with patch.object(primary, "close", side_effect=OSError("primary failed")):
                        with self.assertRaisesRegex(OSError, "primary failed"):
                            pool.submit(replacement.close).result(timeout=5)
                    return transfer(*args)

                with patch.object(module, "_transfer_exit", fail_before_transfer):
                    with sdk:
                        sdk.set_httpx_client(replacement)
                sdk.close_displaced_clients()
                self.assertEqual(shared.exits, [None])
                self.assertFalse(sdk._displaced_clients)

    async def test_interrupted_older_exit_does_not_close_completed_replacement_slot(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous):
                    first, error = ValueError("first"), OSError("mount failed")
                    interrupt = asyncio.CancelledError if asynchronous else KeyboardInterrupt

                    class InterruptedTransport(SharedContextTransport):
                        interrupted = False

                        def __exit__(self, exc_type, exc_val, exc_tb):
                            if exc_val is first and not self.interrupted:
                                self.interrupted = True
                                raise interrupt()
                            super().__exit__(exc_type, exc_val, exc_tb)

                    shared, mount = InterruptedTransport(), CloseSensitiveTransport()
                    sdk = make_client(cls, transport=shared)
                    factory = httpx2.AsyncClient if asynchronous else httpx2.Client
                    manual = factory(transport=shared, mounts={"https://m.test": mount})
                    with self.assertRaises(ValueError):
                        if asynchronous:
                            async with sdk:
                                sdk.set_async_httpx_client(manual)
                                raise first
                        else:
                            with sdk:
                                sdk.set_httpx_client(manual)
                                raise first
                    enter = "__aenter__" if asynchronous else "__enter__"
                    with patch.object(mount, enter, side_effect=error), self.assertRaises(interrupt):
                        if asynchronous:
                            await sdk.__aenter__()
                        else:
                            sdk.__enter__()
                    self.assertEqual(shared.exits, [error])
                    with patch.object(shared, "close", wraps=shared.close) as close:
                        if asynchronous:
                            await sdk.aclose_displaced_clients()
                        else:
                            sdk.close_displaced_clients()
                        self.assertEqual(shared.exits, [error, first])
                        close.assert_called_once()

    async def test_replacement_close_during_transport_entry_leaves_one_exit(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous):
                    class ReplaceOnEntry(SingleCloseTransport):
                        def __enter__(self):
                            sdk.set_httpx_client(replacement)
                            replacement.close()
                            return super().__enter__()

                        async def __aenter__(self):
                            sdk.set_async_httpx_client(replacement)
                            await replacement.aclose()
                            return super().__enter__()

                    shared = ReplaceOnEntry()
                    sdk = make_client(cls, transport=shared)
                    if asynchronous:
                        replacement = httpx2.AsyncClient(transport=shared)
                        async with sdk:
                            self.assertFalse(shared.closed)
                    else:
                        replacement = httpx2.Client(transport=shared)
                        with sdk:
                            self.assertFalse(shared.closed)
                    self.assertEqual(shared.exits, [None])
                    self.assertTrue(shared.closed)
                    self.assertNotIn("__aenter__" if asynchronous else "__enter__", vars(shared))

    async def test_replacement_close_during_primary_entry_preserves_pending_mount(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                for mount_type in (SingleCloseTransport, CloseSensitiveTransport):
                    with self.subTest(client=cls.__name__, asynchronous=asynchronous, mount=mount_type.__name__):
                        await self._close_during_primary_entry(cls, asynchronous, mount_type())

    async def _close_during_primary_entry(self, cls, asynchronous, shared):
        class ReplaceOnEntry(CloseSensitiveTransport):
            def __enter__(self):
                sdk.set_httpx_client(replacement)
                replacement.close()
                return self

            async def __aenter__(self):
                sdk.set_async_httpx_client(replacement)
                await replacement.aclose()
                return self

        mounts = {"https://other.test": shared}
        sdk = make_client(cls, transport=ReplaceOnEntry(), mounts=mounts)
        with patch.object(shared, "close", wraps=shared.close) as close:
            if asynchronous:
                replacement = httpx2.AsyncClient(mounts=mounts)
                async with sdk:
                    self.assertFalse(shared.closed)
            else:
                replacement = httpx2.Client(mounts=mounts)
                with sdk:
                    self.assertFalse(shared.closed)
            close.assert_called_once_with()
        if isinstance(shared, SingleCloseTransport):
            self.assertEqual(shared.entries, 1)
            self.assertEqual(shared.exits, [None])
        self.assertTrue(shared.closed)
        self.assertNotIn("__aenter__" if asynchronous else "__enter__", vars(shared))

    async def test_replacement_close_during_inherited_exit_handoff(self):
        for cls in (Client, AuthenticatedClient):
            for asynchronous in (False, True):
                with self.subTest(client=cls.__name__, asynchronous=asynchronous), ThreadPoolExecutor(1) as pool:
                    shared = CloseSensitiveTransport()
                    sdk = make_client(cls, transport=shared)
                    if asynchronous:
                        replacement = httpx2.AsyncClient(transport=shared)
                        claim_name = "_claim_async_transport_close"
                    else:
                        replacement = httpx2.Client(transport=shared)
                        claim_name = "_claim_sync_transport_close"
                    claim = getattr(sdk, claim_name)

                    def close_after_claim(*args):
                        release = claim(*args)
                        if asynchronous:
                            pool.submit(asyncio.run, replacement.aclose()).result(timeout=5)
                        else:
                            pool.submit(replacement.close).result(timeout=5)
                        return release

                    with patch.object(cls, claim_name, side_effect=close_after_claim), patch.object(
                        shared, "close", wraps=shared.close
                    ) as close:
                        if asynchronous:
                            async with sdk:
                                original = sdk.get_async_httpx_client()
                                sdk.set_async_httpx_client(replacement)
                        else:
                            with sdk:
                                original = sdk.get_httpx_client()
                                sdk.set_httpx_client(replacement)
                        self.assertTrue(original.is_closed)
                        self.assertTrue(replacement.is_closed)
                        close.assert_called_once_with()
                    self.assertTrue(shared.closed)
                    self.assertNotIn("__aenter__" if asynchronous else "__enter__", vars(shared))

    def test_close_racing_with_transfer_cannot_strand_an_exit(self):
        from busbar_admin import client as module

        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__), ThreadPoolExecutor(1) as pool:
                shared = SingleCloseTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.Client(transport=shared)
                transfer = module._transfer_exit

                def close_before_transfer(*args):
                    pool.submit(replacement.close).result(timeout=5)
                    return transfer(*args)

                with patch.object(module, "_transfer_exit", close_before_transfer):
                    with sdk:
                        sdk.set_httpx_client(replacement)
                sdk.close_displaced_clients()
                self.assertEqual(shared.exits, [None])
                self.assertTrue(shared.closed)
                self.assertFalse(sdk._displaced_clients)

    async def test_async_close_before_transfer_leaves_cleanup_to_context_exit(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                shared = SingleCloseTransport()
                sdk = make_client(cls, transport=shared)
                replacement = httpx2.AsyncClient(transport=shared)
                async with sdk:
                    sdk.set_async_httpx_client(replacement)
                    await replacement.aclose()
                self.assertEqual(shared.exits, [None])
                self.assertTrue(shared.closed)
                self.assertFalse(sdk._displaced_async_clients)

    def test_manual_mount_failure_unwinds_only_outstanding_entries(self):
        for cls in (Client, AuthenticatedClient):
            for inherited in (False, True):
                with self.subTest(client=cls.__name__, inherited=inherited):
                    shared, mount = RetryExitTransport(), CloseSensitiveTransport()
                    sdk = make_client(cls, transport=shared)
                    manual = httpx2.Client(transport=shared, mounts={"https://m.test": mount})
                    first, error = ValueError("first"), OSError("mount failed")
                    if inherited:
                        with self.assertRaises(ValueError), sdk:
                            sdk.set_httpx_client(manual)
                            raise first
                    else:
                        sdk.set_httpx_client(manual)
                    with patch.object(mount, "__enter__", side_effect=error), self.assertRaises(OSError) as caught:
                        with sdk:
                            self.fail("entry must fail")
                    self.assertIs(caught.exception, error)
                    sdk.close_displaced_clients()
                    self.assertEqual(shared.exits, [error, first] if inherited else [error])
                    self.assertTrue(manual.is_closed)
                    with self.assertRaisesRegex(RuntimeError, "set_httpx_client"):
                        sdk.get_httpx_client()
                    self.assertFalse(sdk._displaced_clients)

    async def test_manual_async_mount_failure_unwinds_only_outstanding_entries(self):
        for cls in (Client, AuthenticatedClient):
            for inherited in (False, True):
                with self.subTest(client=cls.__name__, inherited=inherited):
                    shared, mount = RetryExitTransport(), CloseSensitiveTransport()
                    sdk = make_client(cls, transport=shared)
                    manual = httpx2.AsyncClient(transport=shared, mounts={"https://m.test": mount})
                    first, error = ValueError("first"), OSError("mount failed")
                    if inherited:
                        with self.assertRaises(ValueError):
                            async with sdk:
                                sdk.set_async_httpx_client(manual)
                                raise first
                    else:
                        sdk.set_async_httpx_client(manual)
                    with patch.object(mount, "__aenter__", side_effect=error), self.assertRaises(OSError) as caught:
                        async with sdk:
                            self.fail("entry must fail")
                    self.assertIs(caught.exception, error)
                    await sdk.aclose_displaced_clients()
                    self.assertEqual(shared.exits, [error, first] if inherited else [error])
                    self.assertTrue(manual.is_closed)
                    with self.assertRaisesRegex(RuntimeError, "set_async_httpx_client"):
                        sdk.get_async_httpx_client()
                    self.assertFalse(sdk._displaced_async_clients)
