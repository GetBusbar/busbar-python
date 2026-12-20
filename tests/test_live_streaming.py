import asyncio
import gzip
import unittest

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import get_audit_stream, get_metrics, get_metrics_hooks, get_records_stream
from busbar_admin.client import _long_poll_timeout, _stream_timeout
from busbar_admin.models import Error, MetricsDocument
from busbar_admin.models.describe import _parse_runtime
from busbar_admin.types import _aiter_sse, _iter_sse
from tests.wire_fixtures import error_body

FRAME = b"event: audit\ndata: {\"id\":1}\nid: 1\nretry: 500\n\n"
HEARTBEAT = b": keepalive\n\n"
CLIENT_TIMEOUT = httpx2.Timeout(connect=1, read=30, write=2, pool=3)
STREAM_TIMEOUT = {"connect": 1, "read": 90.0, "write": 2, "pool": 3}

STREAM_QUERIES = (
    (get_audit_stream, {"chain": "main", "action": "key.rotate", "severity": "warning", "limit": 12}),
    (get_records_stream, {"cursor": "cursor+/=", "limit": 7, "from_ms": 1000, "provider": "test provider"}),
)


class LiveSyncStream(httpx2.SyncByteStream):
    closed = False

    def __iter__(self):
        yield HEARTBEAT
        yield FRAME[:17]
        yield FRAME[17:]
        raise AssertionError("The consumer tried to read beyond the live event")

    def close(self):
        self.closed = True


class LiveAsyncStream(httpx2.AsyncByteStream):
    closed = False

    async def __aiter__(self):
        yield HEARTBEAT
        yield FRAME
        await asyncio.Future()

    async def aclose(self):
        self.closed = True


class LiveStreaming(unittest.IsolatedAsyncioTestCase):
    def client(self, handler, **kwargs):
        return AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            httpx_args={"transport": httpx2.MockTransport(handler)},
            **kwargs,
        )

    def test_stream_timeout_preserves_caller_read_policy(self):
        self.assertIsNone(_stream_timeout(None))
        for read, expected in ((30.0, 90.0), (120.0, 120.0), (None, None)):
            with self.subTest(read=read):
                timeout = httpx2.Timeout(connect=1, read=read, write=2, pool=3)
                self.assertEqual(_stream_timeout(timeout).as_dict(), {**STREAM_TIMEOUT, "read": expected})

    def test_single_newline_heartbeats_do_not_count_against_frame_limit(self):
        frame = b"event: audit\n: event comment\ndata: 1\n\n"
        chunks = (b": keepalive\n: keep", b"alive", b"\n: keepalive\n", frame)
        self.assertEqual(list(_iter_sse(iter(chunks), len(frame))), [frame.decode()])

    def test_oversized_split_leading_heartbeat_does_not_count_against_frame_limit(self):
        max_response_bytes = len(FRAME)
        for chunks in (
            (b": keepalive " + b"x" * max_response_bytes, b" continued\r", b"\n" + FRAME),
            (b":", b" keepalive " + b"x" * max_response_bytes + b"\n" + FRAME),
        ):
            with self.subTest(chunks=chunks):
                self.assertEqual(list(_iter_sse(iter(chunks), max_response_bytes)), [FRAME.decode()])

    def test_sync_delivers_before_eof_and_closes_on_exit(self):
        for endpoint, query in STREAM_QUERIES:
            with self.subTest(endpoint=endpoint.__name__):
                stream = LiveSyncStream()

                def handle(request):
                    self.assertEqual(request.headers["accept"], "text/event-stream")
                    self.assertEqual(request.headers["last-event-id"], "previous-event")
                    self.assertEqual(
                        sorted(request.url.params.multi_items()),
                        sorted((key, str(value)) for key, value in query.items()),
                    )
                    self.assertEqual(request.extensions["timeout"], STREAM_TIMEOUT)
                    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=stream)

                with self.client(handle, max_response_bytes=len(FRAME), timeout=CLIENT_TIMEOUT) as client:
                    with endpoint.stream_sync(client=client, last_event_id="previous-event", **query) as events:
                        for frame in events:
                            self.assertEqual(frame, FRAME.decode())
                            self.assertFalse(stream.closed)
                            break
                        else:
                            self.fail("The stream did not deliver an event")
                    self.assertTrue(stream.closed)

    async def test_async_delivers_before_eof_and_closes_on_exit(self):
        for endpoint, query in STREAM_QUERIES:
            with self.subTest(endpoint=endpoint.__name__):
                stream = LiveAsyncStream()

                async def handle(request):
                    self.assertEqual(request.headers.get("accept"), "text/event-stream")
                    self.assertEqual(request.headers["last-event-id"], "previous-event")
                    self.assertEqual(
                        sorted(request.url.params.multi_items()),
                        sorted((key, str(value)) for key, value in query.items()),
                    )
                    self.assertEqual(request.extensions["timeout"], STREAM_TIMEOUT)
                    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=stream)

                async def consume():
                    async with self.client(handle, max_response_bytes=len(FRAME), timeout=CLIENT_TIMEOUT) as client:
                        async with endpoint.stream_asyncio(client=client, last_event_id="previous-event", **query) as events:
                            async for frame in events:
                                self.assertEqual(frame, FRAME.decode())
                                self.assertFalse(stream.closed)
                                break
                            else:
                                self.fail("The stream did not deliver an event")
                        self.assertTrue(stream.closed)

                await asyncio.wait_for(consume(), timeout=2)

    def test_line_endings_and_comments_inside_an_event(self):
        frame = b"event: audit\n: comment\ndata: 1\n\n"
        crlf = frame.replace(b"\n", b"\r\n")
        for chunks in ((crlf,), (frame.replace(b"\n", b"\r"),), tuple(bytes([b]) for b in crlf)):
            with self.subTest(chunks=chunks):
                self.assertEqual(list(_iter_sse(iter(chunks), len(frame))), [frame.decode()])

    async def test_incomplete_trailing_frame_is_discarded_at_end_of_stream(self):
        complete = b"id: 4\ndata: {\"id\":4}\n\n"
        for truncated in (b"id: 5\ndata: {\"id\":", b"id: 5\ndata: {\"id\":5}\n"):
            with self.subTest(truncated=truncated):
                chunks = (complete, truncated)
                limit = len(complete) + len(truncated)
                self.assertEqual(list(_iter_sse(iter(chunks), limit)), [complete.decode()])

                async def achunks(items=chunks):
                    for item in items:
                        yield item

                self.assertEqual([frame async for frame in _aiter_sse(achunks(), limit)], [complete.decode()])

    async def test_consecutive_sse_frames_reset_state_and_per_frame_budget(self):
        frame1 = b"event: audit\nid: 1\ndata: alpha\n\n"
        frame2 = b"event: audit\nid: 2\ndata: beta-second\n\n"
        combined = frame1 + frame2
        limit = max(len(frame1), len(frame2))
        split = tuple(combined[i : i + 5] for i in range(0, len(combined), 5))
        expected = [frame1.decode(), frame2.decode()]
        for chunks in ((combined,), split):
            with self.subTest(chunks=len(chunks)):
                self.assertEqual(list(_iter_sse(iter(chunks), limit)), expected)

                async def achunks(items=chunks):
                    for item in items:
                        yield item

                got = [frame async for frame in _aiter_sse(achunks(), limit)]
                self.assertEqual(got, expected)

    def test_leading_bom_does_not_count_against_the_frame_limit(self):
        bom = b"\xef\xbb\xbf"
        for chunks in (
            (bom + FRAME,),
            (bom[:1], bom[1:] + FRAME),
            (bom[:2], bom[2:] + FRAME),
            (bom[:1], b"", bom[1:2], bom[2:], FRAME),
        ):
            with self.subTest(chunks=chunks):
                self.assertEqual(list(_iter_sse(iter(chunks), len(FRAME))), [FRAME.decode()])
                with self.assertRaisesRegex(ValueError, "SSE frame exceeds"):
                    list(_iter_sse(iter(chunks), len(FRAME) - 1))

    def test_split_bom_prefix_followed_by_other_bytes_is_preserved(self):
        frame = b"\xef\xbbx\ndata: 1\n\n"
        chunks = (frame[:1], frame[1:2], frame[2:])
        self.assertEqual(list(_iter_sse(iter(chunks), len(frame))), [frame.decode(errors="replace")])

    async def test_async_frame_limit_closes_the_response(self):
        stream = LiveAsyncStream()

        async def handle(request):
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=stream)

        async with self.client(handle, max_response_bytes=len(FRAME) - 1) as client:
            with self.assertRaisesRegex(ValueError, "SSE frame exceeds"):
                async with get_audit_stream.stream_asyncio(client=client) as events:
                    await asyncio.wait_for(anext(events), timeout=2)
            self.assertTrue(stream.closed)

    def test_frame_limit_closes_the_response(self):
        stream = LiveSyncStream()

        def handle(request):
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=stream)

        with self.client(handle, max_response_bytes=len(FRAME) - 1) as client:
            with self.assertRaisesRegex(ValueError, "SSE frame exceeds"):
                with get_audit_stream.stream_sync(client=client) as events:
                    next(events)
            self.assertTrue(stream.closed)

    def test_cross_origin_redirect_strips_custom_auth_and_parses_error(self):
        def handle(request):
            if request.url.host == "admin.test":
                self.assertEqual(request.headers["x-admin-token"], "secret")
                self.assertEqual(request.headers["cookie"], "session=topsecret")
                return httpx2.Response(302, headers={"Location": "https://other.test/stream"})
            self.assertNotIn("x-admin-token", request.headers)
            self.assertNotIn("cookie", request.headers)
            return httpx2.Response(401, json=error_body("unauthorized", "denied"))

        with self.client(
            handle,
            follow_redirects=True,
            auth_header_name="x-admin-token",
            prefix="",
            cookies={"session": "topsecret"},
        ) as client:
            with get_records_stream.stream_sync(client=client) as response:
                self.assertEqual(response.status_code, 401)
                self.assertIsInstance(response.parsed, Error)
                self.assertEqual(response.parsed.error.code, "unauthorized")

    def test_metrics_negotiate_json(self):
        def handle(request):
            self.assertEqual(request.headers["accept"], "application/json")
            return httpx2.Response(200, json={"cursor": None, "families": []})

        with self.client(handle) as client:
            for endpoint in (get_metrics, get_metrics_hooks):
                with self.subTest(endpoint=endpoint.__name__):
                    self.assertIsInstance(endpoint.sync(client=client), MetricsDocument)

    def test_live_stream_bounds_intermediate_auth_200_sync(self):
        class TwoStepAuth(httpx2.Auth):
            def sync_auth_flow(self, request):
                response = yield request
                response.read()
                retry = httpx2.Request(request.method, request.url, headers=request.headers)
                yield retry

        for prebuffered in (False, True):
            with self.subTest(prebuffered=prebuffered):
                calls = 0

                def handle(request):
                    nonlocal calls
                    calls += 1
                    if calls == 1:
                        if prebuffered:
                            return httpx2.Response(200, content=b"x" * 100)
                        return httpx2.Response(200, stream=httpx2.ByteStream(b"x" * 100))
                    # Final response (9 bytes) fits under max_response_bytes=10 so only the
                    # intermediate auth 200 can trigger the budget refusal.
                    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=httpx2.ByteStream(b"data: k\n\n"))

                with AuthenticatedClient(
                    base_url="https://admin.test",
                    token="secret",
                    max_response_bytes=10,
                    httpx_args={"transport": httpx2.MockTransport(handle), "auth": TwoStepAuth()},
                ) as client:
                    with self.assertRaisesRegex(ValueError, "exceeds configured size limit"):
                        with get_audit_stream.stream_sync(client=client):
                            self.fail("intermediate auth 200 must not bypass response budget")

    async def test_live_stream_bounds_intermediate_auth_200_async(self):
        class TwoStepAuth(httpx2.Auth):
            async def async_auth_flow(self, request):
                response = yield request
                await response.aread()
                retry = httpx2.Request(request.method, request.url, headers=request.headers)
                yield retry

        for prebuffered in (False, True):
            with self.subTest(prebuffered=prebuffered):
                calls = 0

                async def handle(request):
                    nonlocal calls
                    calls += 1
                    if calls == 1:
                        if prebuffered:
                            return httpx2.Response(200, content=b"x" * 100)
                        return httpx2.Response(200, stream=httpx2.ByteStream(b"x" * 100))
                    # Final response (9 bytes) fits under max_response_bytes=10 so only the
                    # intermediate auth 200 can trigger the budget refusal.
                    return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=httpx2.ByteStream(b"data: k\n\n"))

                async with AuthenticatedClient(
                    base_url="https://admin.test",
                    token="secret",
                    max_response_bytes=10,
                    httpx_args={"transport": httpx2.MockTransport(handle), "auth": TwoStepAuth()},
                ) as client:
                    with self.assertRaisesRegex(ValueError, "exceeds configured size limit"):
                        async with get_audit_stream.stream_asyncio(client=client):
                            self.fail("intermediate auth 200 must not bypass response budget")

    def test_live_stream_counts_decoded_bytes_for_compressed_intermediate_auth_200_sync(self):
        class TwoStepAuth(httpx2.Auth):
            def sync_auth_flow(self, request):
                response = yield request
                response.read()
                yield httpx2.Request(request.method, request.url, headers=request.headers)

        # Gzipped 200 bytes compresses to ~25 bytes on wire, exceeding a 50-byte decoded budget.
        compressed_large = gzip.compress(b"A" * 200)
        self.assertLess(len(compressed_large), 50)
        # Gzipped 5 bytes expands to >20 bytes on wire (gzip header/footer), fitting a 10-byte decoded budget.
        compressed_small = gzip.compress(b"hello")
        self.assertGreater(len(compressed_small), 10)

        calls = 0

        def handle_large(request):
            nonlocal calls
            calls += 1
            if calls == 1:
                return httpx2.Response(
                    200,
                    headers={"content-encoding": "gzip"},
                    stream=httpx2.ByteStream(compressed_large),
                )
            # Final response (9 bytes) fits under max_response_bytes=50 so only the compressed
            # intermediate auth 200 (200 decoded bytes) can trigger the budget refusal.
            return httpx2.Response(200, stream=httpx2.ByteStream(b"data: k\n\n"))

        with AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            max_response_bytes=50,
            httpx_args={"transport": httpx2.MockTransport(handle_large), "auth": TwoStepAuth()},
        ) as client:
            with self.assertRaisesRegex(ValueError, "exceeds configured size limit"):
                with get_audit_stream.stream_sync(client=client):
                    self.fail("compressed intermediate 200 exceeding decoded budget must fail")

        calls_small = 0

        def handle_small(request):
            nonlocal calls_small
            calls_small += 1
            if calls_small == 1:
                return httpx2.Response(
                    200,
                    headers={"content-encoding": "gzip"},
                    stream=httpx2.ByteStream(compressed_small),
                )
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=httpx2.ByteStream(b"data: ok\n\n"))

        with AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            max_response_bytes=10,
            httpx_args={"transport": httpx2.MockTransport(handle_small), "auth": TwoStepAuth()},
        ) as client:
            with get_audit_stream.stream_sync(client=client) as events:
                self.assertEqual(next(events), "data: ok\n\n")

    async def test_live_stream_counts_decoded_bytes_for_compressed_intermediate_auth_200_async(self):
        class TwoStepAuth(httpx2.Auth):
            async def async_auth_flow(self, request):
                response = yield request
                await response.aread()
                yield httpx2.Request(request.method, request.url, headers=request.headers)

        compressed_large = gzip.compress(b"A" * 200)
        compressed_small = gzip.compress(b"hello")

        calls = 0

        async def handle_large(request):
            nonlocal calls
            calls += 1
            if calls == 1:
                return httpx2.Response(
                    200,
                    headers={"content-encoding": "gzip"},
                    stream=httpx2.ByteStream(compressed_large),
                )
            # Final response (9 bytes) fits under max_response_bytes=50 so only the compressed
            # intermediate auth 200 (200 decoded bytes) can trigger the budget refusal.
            return httpx2.Response(200, stream=httpx2.ByteStream(b"data: k\n\n"))

        async with AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            max_response_bytes=50,
            httpx_args={"transport": httpx2.MockTransport(handle_large), "auth": TwoStepAuth()},
        ) as client:
            with self.assertRaisesRegex(ValueError, "exceeds configured size limit"):
                async with get_audit_stream.stream_asyncio(client=client):
                    self.fail("compressed intermediate 200 exceeding decoded budget must fail")

        calls_small = 0

        async def handle_small(request):
            nonlocal calls_small
            calls_small += 1
            if calls_small == 1:
                return httpx2.Response(
                    200,
                    headers={"content-encoding": "gzip"},
                    stream=httpx2.ByteStream(compressed_small),
                )
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=httpx2.ByteStream(b"data: ok\n\n"))

        async with AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            max_response_bytes=10,
            httpx_args={"transport": httpx2.MockTransport(handle_small), "auth": TwoStepAuth()},
        ) as client:
            async with get_audit_stream.stream_asyncio(client=client) as events:
                self.assertEqual(await anext(events), "data: ok\n\n")

    def test_frame_limit_error_survives_stream_close_failure_sync(self):
        class FailingCloseSyncStream(LiveSyncStream):
            def close(self):
                super().close()
                raise OSError("close failed")

        def handle(request):
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=FailingCloseSyncStream())

        with self.client(handle, max_response_bytes=len(FRAME) - 1) as client:
            with self.assertRaisesRegex(ValueError, "SSE frame exceeds") as raised:
                with get_audit_stream.stream_sync(client=client) as events:
                    next(events)
            self.assertIsInstance(raised.exception.__cause__, OSError)

    async def test_frame_limit_error_survives_stream_close_failure_async(self):
        class FailingCloseAsyncStream(LiveAsyncStream):
            async def aclose(self):
                await super().aclose()
                raise OSError("close failed")

        async def handle(request):
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, stream=FailingCloseAsyncStream())

        async with self.client(handle, max_response_bytes=len(FRAME) - 1) as client:
            with self.assertRaisesRegex(ValueError, "SSE frame exceeds") as raised:
                async with get_audit_stream.stream_asyncio(client=client) as events:
                    await asyncio.wait_for(anext(events), timeout=2)
            self.assertIsInstance(raised.exception.__cause__, OSError)

    def test_long_poll_wait_widens_default_read_timeout(self):
        from busbar_admin.api.default import get_records

        seen_timeouts = []

        def handle(request):
            seen_timeouts.append(request.extensions.get("timeout"))
            return httpx2.Response(401, json=error_body("unauthorized", "denied"))

        with self.client(handle) as client:
            get_records.sync_detailed(client=client, wait=30)
        self.assertEqual(len(seen_timeouts), 1)
        self.assertGreaterEqual(seen_timeouts[0]["read"], 45.0)

    async def test_async_long_poll_wait_widens_default_read_timeout(self):
        from busbar_admin.api.default import get_records

        seen_timeouts = []

        async def handle(request):
            seen_timeouts.append(request.extensions.get("timeout"))
            return httpx2.Response(401, json=error_body("unauthorized", "denied"))

        async with self.client(handle) as client:
            await get_records.asyncio_detailed(client=client, wait=30)
        self.assertEqual(len(seen_timeouts), 1)
        self.assertEqual(seen_timeouts[0]["read"], 45.0)

    def test_long_poll_wait_from_client_params_widens_and_request_wait_overrides(self):
        from busbar_admin.api.default import get_records

        seen = []

        def handle(request):
            seen.append((request.url.params.get("wait"), request.extensions.get("timeout")["read"]))
            return httpx2.Response(401, json=error_body("unauthorized", "denied"))

        client = AuthenticatedClient(
            base_url="https://admin.test",
            token="secret",
            timeout=httpx2.Timeout(10.0),
            httpx_args={"transport": httpx2.MockTransport(handle), "params": {"wait": "30"}},
        )
        with client:
            get_records.sync_detailed(client=client)
            get_records.sync_detailed(client=client, wait=5)
        self.assertEqual(seen, [("30", 45.0), ("5", 20.0)])

    async def test_async_sse_propagates_cancellation_during_iterator_aclose(self):
        from busbar_admin.types import _aiter_sse

        closing = asyncio.Event()

        class BlockingCloseChunks:
            def __aiter__(self):
                return self

            async def __anext__(self):
                return b"data: " + b"x" * 64 + b"\n\n"

            async def aclose(self):
                closing.set()
                await asyncio.Future()

        async def run():
            async for _ in _aiter_sse(BlockingCloseChunks(), limit=16):
                pass

        task = asyncio.create_task(run())
        await asyncio.wait_for(closing.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task

    async def test_async_sse_propagates_cancellation_during_normal_early_close(self):
        from busbar_admin.types import _aiter_sse

        closing = asyncio.Event()

        class BlockingCloseChunks:
            def __init__(self):
                self.sent = False

            def __aiter__(self):
                return self

            async def __anext__(self):
                if not self.sent:
                    self.sent = True
                    return b"data: hello\n\n"
                raise StopAsyncIteration

            async def aclose(self):
                closing.set()
                await asyncio.Future()

        async def run():
            stream = _aiter_sse(BlockingCloseChunks(), limit=1024)
            event = await anext(stream)
            self.assertEqual(event, "data: hello\n\n")
            await stream.aclose()

        task = asyncio.create_task(run())
        await asyncio.wait_for(closing.wait(), timeout=5)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task

    def test_stream_sync_rejects_oversized_non_200_response(self):
        for status in (401, 503):
            for client_cls in (Client, AuthenticatedClient):
                with self.subTest(status=status, client=client_cls.__name__):
                    def handle(_request, status=status):
                        return httpx2.Response(status, content=b"x" * 128)

                    kwargs = {
                        "base_url": "https://admin.test",
                        "httpx_args": {"transport": httpx2.MockTransport(handle)},
                        "max_response_bytes": 32,
                    }
                    if client_cls is AuthenticatedClient:
                        kwargs["token"] = "secret"
                    with client_cls(**kwargs) as client:
                        with self.assertRaisesRegex(ValueError, "response.*limit"):
                            with get_audit_stream.stream_sync(client=client):
                                pass

    async def test_stream_asyncio_rejects_oversized_non_200_response(self):
        for status in (401, 503):
            for client_cls in (Client, AuthenticatedClient):
                with self.subTest(status=status, client=client_cls.__name__):
                    async def handle(_request, status=status):
                        return httpx2.Response(status, content=b"x" * 128)

                    kwargs = {
                        "base_url": "https://admin.test",
                        "httpx_args": {"transport": httpx2.MockTransport(handle)},
                        "max_response_bytes": 32,
                    }
                    if client_cls is AuthenticatedClient:
                        kwargs["token"] = "secret"
                    async with client_cls(**kwargs) as client:
                        with self.assertRaisesRegex(ValueError, "response.*limit"):
                            async with get_audit_stream.stream_asyncio(client=client):
                                pass

    def test_long_poll_timeout_handles_non_finite_overflow_and_clamps(self):
        base = httpx2.Timeout(connect=1.0, read=10.0, write=2.0, pool=3.0)
        for bad in ("nan", "inf", "-inf", "1e400", 10**400):
            with self.subTest(wait=bad):
                self.assertEqual(_long_poll_timeout(base, {"wait": bad}), base)
        clamped = _long_poll_timeout(base, {"wait": "1e9"})
        self.assertIsNotNone(clamped)
        self.assertEqual(clamped.read, 45.0)

    def test_long_poll_timeout_falls_back_to_client_params_and_prefers_request_wait(self):
        base = httpx2.Timeout(connect=1.0, read=10.0, write=2.0, pool=3.0)
        for params in (None, {}):
            with self.subTest(params=params):
                self.assertEqual(_long_poll_timeout(base, params, {"wait": "30"}).read, 45.0)
        self.assertEqual(_long_poll_timeout(base, {"wait": "5"}, {"wait": "30"}).read, 20.0)
        self.assertEqual(_long_poll_timeout(base, {"wait": "30"}, {"wait": "5"}).read, 45.0)

    def test_nullable_object_parser_chains_nested_cause(self):
        with self.assertRaises(ValueError) as ctx:
            _parse_runtime({"plane": 123})
        self.assertIsNotNone(ctx.exception.__cause__)
        with self.assertRaises(ValueError) as non_dict_ctx:
            _parse_runtime(123)
        self.assertIsNone(non_dict_ctx.exception.__cause__)

    def test_sse_stream_paths_match_openapi_and_generated_endpoints(self):
        import importlib
        import json
        import pathlib
        import pkgutil

        import busbar_admin.api.default as default_api
        from busbar_admin.client import _SSE_STREAM_PATHS

        spec = json.loads((pathlib.Path(__file__).resolve().parents[1] / "openapi.json").read_text())
        spec_sse_paths = {
            path
            for path, methods in spec["paths"].items()
            for op in methods.values()
            if isinstance(op, dict)
            and any(
                "text/event-stream" in (resp.get("content") or {})
                for resp in (op.get("responses") or {}).values()
                if isinstance(resp, dict)
            )
        }
        self.assertEqual(
            _SSE_STREAM_PATHS,
            frozenset(spec_sse_paths),
            "client._SSE_STREAM_PATHS must match every text/event-stream path in openapi.json",
        )

        # Every endpoint module exposing stream_sync/stream_asyncio must correspond to _SSE_STREAM_PATHS.
        # Ignore compatibility alias modules (which re-export canonical modules without defining _get_kwargs).
        stream_urls = set()
        for info in pkgutil.iter_modules(default_api.__path__):
            mod = importlib.import_module(f"busbar_admin.api.default.{info.name}")
            has_sync = hasattr(mod, "stream_sync")
            has_async = hasattr(mod, "stream_asyncio")
            self.assertEqual(has_sync, has_async, f"{info.name} must expose both or neither stream helper")
            if has_sync:
                kwargs = mod._get_kwargs()
                stream_urls.add(kwargs["url"])
        self.assertEqual(
            stream_urls,
            set(_SSE_STREAM_PATHS),
            "endpoint modules exposing stream_sync/stream_asyncio must match client._SSE_STREAM_PATHS",
        )

    def test_iter_sse_and_aiter_sse_consume_two_consecutive_frames(self):
        first = b"event: audit\ndata: {\"id\":1}\n\n"
        second = b"event: audit\ndata: {\"id\":2,\"payload\":\"longer-second-frame\"}\n\n"
        limit = max(len(first), len(second))
        combined = first + second

        async def collect_async(chunks):
            return [frame async for frame in _aiter_sse(chunks, limit)]

        async def async_chunks(parts):
            for part in parts:
                yield part

        for parts in (
            (combined,),
            (combined[:15], combined[15:40], combined[40:]),
            tuple(bytes([b]) for b in combined),
        ):
            with self.subTest(parts=len(parts)):
                self.assertEqual(list(_iter_sse(iter(parts), limit)), [first.decode(), second.decode()])
                self.assertEqual(asyncio.run(collect_async(async_chunks(parts))), [first.decode(), second.decode()])

    async def test_stream_accepts_valid_event_stream_parameters_and_rejects_incompatible_media_types(self):
        for content_type in (
            "text/event-stream; charset=utf-8",
            'TEXT/EVENT-STREAM; charset="UTF-8"',
            'text/event-stream; custom="a;b"',
            r'text/event-stream; custom="a\";b"; charset="utf-8"',
            "text/event-stream;",
            "text/event-stream; charset=utf-8;",
        ):
            with self.subTest(valid=content_type):
                with self.client(
                    lambda _r, ct=content_type: httpx2.Response(
                        200, headers={"content-type": ct}, stream=httpx2.ByteStream(b"data: ok\n\n")
                    )
                ) as client:
                    with get_audit_stream.stream_sync(client=client) as events:
                        self.assertEqual(list(events), ["data: ok\n\n"])

                async def async_ok(ct=content_type):
                    async with self.client(
                        lambda _r: httpx2.Response(
                            200, headers={"content-type": ct}, stream=httpx2.ByteStream(b"data: ok\n\n")
                        )
                    ) as client:
                        async with get_records_stream.stream_asyncio(client=client) as events:
                            return [frame async for frame in events]

                self.assertEqual(await async_ok(), ["data: ok\n\n"])

        for bad_headers in (
            {},
            {"content-type": "application/json"},
            {"content-type": "text/plain; charset=utf-8"},
            {"content-type": "text/event-stream; charset=latin-1"},
            {"content-type": "text/event-stream; malformed"},
            {"content-type": 'text/event-stream; custom="a;b"; charset=latin-1'},
            {"content-type": 'text/event-stream; custom="unfinished'},
        ):
            with self.subTest(bad_headers=bad_headers):
                sync_stream = LiveSyncStream()
                with self.client(
                    lambda _r, h=bad_headers, s=sync_stream: httpx2.Response(200, headers=h, stream=s)
                ) as client:
                    with self.assertRaises(ValueError):
                        with get_audit_stream.stream_sync(client=client):
                            self.fail("incompatible Content-Type must fail before yielding events")
                self.assertTrue(sync_stream.closed)

                async_stream = LiveAsyncStream()
                async with self.client(
                    lambda _r, h=bad_headers, s=async_stream: httpx2.Response(200, headers=h, stream=s)
                ) as client:
                    with self.assertRaises(ValueError):
                        async with get_records_stream.stream_asyncio(client=client):
                            self.fail("incompatible Content-Type must fail before yielding events")
                self.assertTrue(async_stream.closed)
