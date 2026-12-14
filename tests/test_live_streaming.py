import asyncio
import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_audit_stream, get_metrics, get_metrics_hooks, get_records_stream
from busbar_admin.models import Error, MetricsDocument
from tests.wire_fixtures import error_body

FRAME = b"event: audit\ndata: {\"id\":1}\nid: 1\nretry: 500\n\n"
HEARTBEAT = b": keepalive\n\n"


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

    def test_sync_delivers_before_eof_and_closes_on_exit(self):
        for endpoint in (get_audit_stream, get_records_stream):
            with self.subTest(endpoint=endpoint.__name__):
                stream = LiveSyncStream()

                def handle(request):
                    self.assertEqual(request.headers["accept"], "text/event-stream")
                    return httpx2.Response(200, stream=stream)

                with self.client(handle, max_response_bytes=len(FRAME)) as client:
                    with endpoint.stream_sync(client=client) as events:
                        for frame in events:
                            self.assertEqual(frame, FRAME.decode())
                            self.assertFalse(stream.closed)
                            break
                        else:
                            self.fail("The stream did not deliver an event")
                    self.assertTrue(stream.closed)

    async def test_async_delivers_before_eof_and_closes_on_exit(self):
        for endpoint in (get_audit_stream, get_records_stream):
            with self.subTest(endpoint=endpoint.__name__):
                stream = LiveAsyncStream()

                async def handle(request):
                    return httpx2.Response(200, stream=stream)

                async def consume():
                    async with self.client(handle, max_response_bytes=len(FRAME)) as client:
                        async with endpoint.stream_asyncio(client=client) as events:
                            async for frame in events:
                                self.assertEqual(frame, FRAME.decode())
                                self.assertFalse(stream.closed)
                                break
                            else:
                                self.fail("The stream did not deliver an event")
                        self.assertTrue(stream.closed)

                await asyncio.wait_for(consume(), timeout=2)

    def test_frame_limit_closes_the_response(self):
        stream = LiveSyncStream()

        def handle(request):
            return httpx2.Response(200, stream=stream)

        with self.client(handle, max_response_bytes=len(FRAME) - 1) as client:
            with self.assertRaisesRegex(ValueError, "SSE frame exceeds"):
                with get_audit_stream.stream_sync(client=client) as events:
                    next(events)
            self.assertTrue(stream.closed)

    def test_cross_origin_redirect_strips_custom_auth_and_parses_error(self):
        def handle(request):
            if request.url.host == "admin.test":
                self.assertEqual(request.headers["x-admin-token"], "secret")
                return httpx2.Response(302, headers={"Location": "https://other.test/stream"})
            self.assertNotIn("x-admin-token", request.headers)
            return httpx2.Response(401, json=error_body("unauthorized", "denied"))

        with self.client(handle, follow_redirects=True, auth_header_name="x-admin-token", prefix="") as client:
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
