import asyncio
import gzip
import unittest

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import get_api_v1_admin_openapi_json


class ResponseLimits(unittest.TestCase):
    def test_size_limit_preserves_error_when_stream_close_fails(self):
        class Body(httpx2.SyncByteStream, httpx2.AsyncByteStream):
            def __iter__(self):
                yield b"x" * 64

            async def __aiter__(self):
                yield b"x" * 64

            def close(self):
                raise OSError("stream close failed")

            async def aclose(self):
                self.close()

        client = Client(
            base_url="https://example.test",
            max_response_bytes=16,
            httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200, stream=Body()))},
        )

        async def run():
            async with client:
                await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

        with self.subTest(asynchronous=False), client:
            with self.assertRaisesRegex(ValueError, "response.*limit") as raised:
                get_api_v1_admin_openapi_json.sync_detailed(client=client)
            self.assertIsInstance(raised.exception.__cause__, OSError)
        with self.subTest(asynchronous=True):
            with self.assertRaisesRegex(ValueError, "response.*limit") as raised:
                asyncio.run(run())
            self.assertIsInstance(raised.exception.__cause__, OSError)

    def test_sync_size_limit_closes_response(self):
        class Body(httpx2.SyncByteStream):
            closed = False

            def __iter__(self):
                yield b'{"body":"'
                yield b"x" * 64
                yield b'"}'

            def close(self):
                self.closed = True

        body = Body()
        client = Client(
            base_url="https://example.test",
            max_response_bytes=16,
            httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200, stream=body))},
        )
        with client:
            with self.assertRaisesRegex(ValueError, "response.*limit"):
                get_api_v1_admin_openapi_json.sync_detailed(client=client)
        self.assertTrue(body.closed)

    def test_async_size_limit_closes_response(self):
        class Body(httpx2.AsyncByteStream):
            closed = False

            async def __aiter__(self):
                yield b"x" * 64

            async def aclose(self):
                self.closed = True

        body = Body()
        client = Client(
            base_url="https://example.test",
            max_response_bytes=16,
            httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200, stream=body))},
        )

        async def run():
            async with client:
                with self.assertRaisesRegex(ValueError, "response.*limit"):
                    await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

        asyncio.run(run())
        self.assertTrue(body.closed)

    def test_compressed_response_exceeding_decoded_limit_closes_stream(self):
        data = b'{"body":"' + b"x" * 1024 + b'"}'
        compressed = gzip.compress(data)
        limit = 64
        self.assertLess(len(compressed), limit)
        self.assertGreater(len(data), limit)

        class Body(httpx2.SyncByteStream, httpx2.AsyncByteStream):
            closed = False

            def __iter__(self):
                yield compressed

            async def __aiter__(self):
                yield compressed

            def close(self):
                self.closed = True

            async def aclose(self):
                self.close()

        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                body = Body()
                client = Client(
                    base_url="https://example.test",
                    max_response_bytes=limit,
                    httpx_args={
                        "transport": httpx2.MockTransport(
                            lambda request: httpx2.Response(
                                200,
                                headers={"content-encoding": "gzip", "content-length": str(len(compressed))},
                                stream=body,
                            )
                        )
                    },
                )

                async def run():
                    async with client:
                        with self.assertRaisesRegex(ValueError, "response.*limit"):
                            await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                        self.assertTrue(body.closed)

                if asynchronous:
                    asyncio.run(run())
                else:
                    with client:
                        with self.assertRaisesRegex(ValueError, "response.*limit"):
                            get_api_v1_admin_openapi_json.sync_detailed(client=client)
                        self.assertTrue(body.closed)

    def test_compressed_response_is_decoded_once_and_headers_preserved(self):
        data = b'{"example":"ok"}'
        compressed = gzip.compress(data)
        self.assertGreater(len(compressed), len(data))
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                client = Client(
                    base_url="https://example.test",
                    max_response_bytes=len(data),
                    httpx_args={
                        "transport": httpx2.MockTransport(
                            lambda request: httpx2.Response(
                                200, headers={"content-encoding": "gzip"}, stream=httpx2.ByteStream(compressed)
                            )
                        )
                    },
                )

                async def run():
                    async with client:
                        return await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

                if asynchronous:
                    response = asyncio.run(run())
                else:
                    with client:
                        response = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                self.assertEqual(response.content, data)
                self.assertEqual(response.headers["content-encoding"], "gzip")
                self.assertEqual(response.parsed["example"], "ok")

    def test_fragmented_body_at_limit(self):
        data = b'{"body":"' + b"x" * 4096 + b'"}'

        class FragmentedBody(httpx2.SyncByteStream, httpx2.AsyncByteStream):
            def __iter__(self):
                for offset in range(0, len(data), 2):
                    yield data[offset:offset + 2]

            async def __aiter__(self):
                for chunk in self:
                    yield chunk

        for asynchronous in (False, True):
            for limit in (len(data), len(data) - 1):
                with self.subTest(asynchronous=asynchronous, limit=limit):
                    client = Client(
                        base_url="https://example.test", max_response_bytes=limit,
                        httpx_args={"transport": httpx2.MockTransport(
                            lambda request: httpx2.Response(200, stream=FragmentedBody())
                        )},
                    )

                    async def run():
                        async with client:
                            return await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

                    def request():
                        if asynchronous:
                            return asyncio.run(run())
                        with client:
                            return get_api_v1_admin_openapi_json.sync_detailed(client=client)

                    if limit == len(data):
                        self.assertEqual(request().content, data)
                    else:
                        with self.assertRaisesRegex(ValueError, "response.*limit"):
                            request()

    def test_redirect_bodies_share_sdk_budget_for_both_transports(self):
        for manual in (False, True):
            for asynchronous in (False, True):
                with self.subTest(manual=manual, asynchronous=asynchronous):
                    seen = []

                    def handle(request):
                        seen.append(request.url.path)
                        if request.url.path == "/api/v1/admin/openapi.json":
                            return httpx2.Response(302, headers={"location": "/final"}, content=b"x" * 15)
                        return httpx2.Response(200, json={})

                    transport = httpx2.MockTransport(handle)
                    client = Client(
                        base_url="https://example.test",
                        max_response_bytes=16,
                        follow_redirects=True,
                        httpx_args={"transport": transport},
                    )
                    if asynchronous:
                        if manual:
                            client.set_async_httpx_client(
                                httpx2.AsyncClient(
                                    base_url="https://example.test", follow_redirects=True, transport=transport
                                )
                            )

                        async def run():
                            async with client:
                                with self.assertRaisesRegex(ValueError, "response.*limit"):
                                    await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

                        asyncio.run(run())
                    else:
                        if manual:
                            client.set_httpx_client(
                                httpx2.Client(
                                    base_url="https://example.test", follow_redirects=True, transport=transport
                                )
                            )
                        with client:
                            with self.assertRaisesRegex(ValueError, "response.*limit"):
                                get_api_v1_admin_openapi_json.sync_detailed(client=client)
                    self.assertEqual(seen, ["/api/v1/admin/openapi.json", "/final"])

    def test_overwriting_attached_hooks_cannot_bypass_redirect_budget(self):
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                seen = []

                def handle(request):
                    seen.append(request.url.path)
                    if request.url.path == "/final":
                        return httpx2.Response(200, json={})
                    return httpx2.Response(302, headers={"location": "/final"}, stream=httpx2.ByteStream(b"x" * 64))

                def observe(response):
                    self.fail("oversized response reached a user hook")

                async def async_observe(response):
                    observe(response)

                args = {
                    "base_url": "https://example.test", "follow_redirects": True,
                    "transport": httpx2.MockTransport(handle),
                }
                client = Client(base_url="https://example.test", max_response_bytes=16)

                async def run():
                    async with httpx2.AsyncClient(**args) as underlying:
                        client.set_async_httpx_client(underlying)
                        underlying.event_hooks = {"response": [async_observe]}
                        await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

                with self.assertRaisesRegex(ValueError, "response.*limit"):
                    if asynchronous:
                        asyncio.run(run())
                    else:
                        with httpx2.Client(**args) as underlying:
                            client.set_httpx_client(underlying)
                            underlying.event_hooks = {"response": [observe]}
                            get_api_v1_admin_openapi_json.sync_detailed(client=client)
                self.assertEqual(seen, ["/api/v1/admin/openapi.json"])

    def test_response_hook_can_read_buffered_body_under_budget(self):
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                observed = []

                def handle(request):
                    return httpx2.Response(200, json={"ok": True})

                def sync_hook(response):
                    observed.append((response.read(), b"".join(response.iter_bytes())))

                async def async_hook(response):
                    data = await response.aread()
                    chunks = [chunk async for chunk in response.aiter_bytes()]
                    observed.append((data, b"".join(chunks)))

                if asynchronous:
                    async def run():
                        async with Client(
                            base_url="https://example.test",
                            httpx_args={
                                "transport": httpx2.MockTransport(handle),
                                "event_hooks": {"response": [async_hook]},
                            },
                        ) as client:
                            return await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)

                    res = asyncio.run(run())
                else:
                    with Client(
                        base_url="https://example.test",
                        httpx_args={
                            "transport": httpx2.MockTransport(handle),
                            "event_hooks": {"response": [sync_hook]},
                        },
                    ) as client:
                        res = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                self.assertEqual(res.status_code, 200)
                self.assertEqual(observed, [(b'{"ok":true}', b'{"ok":true}')])

    def test_manual_client_budget_is_per_sdk_request(self):
        transport = httpx2.MockTransport(lambda request: httpx2.Response(200, json={"padding": "x" * 20}))
        with httpx2.Client(base_url="https://example.test", transport=transport) as underlying:
            small = Client(base_url="https://example.test", max_response_bytes=16).set_httpx_client(underlying)
            large = Client(base_url="https://example.test", max_response_bytes=64).set_httpx_client(underlying)
            self.assertEqual(underlying.event_hooks["response"], [])
            with self.assertRaisesRegex(ValueError, "response.*limit"):
                get_api_v1_admin_openapi_json.sync_detailed(client=small)
            self.assertEqual(get_api_v1_admin_openapi_json.sync_detailed(client=large).status_code, 200)
            self.assertEqual(underlying.get("/").status_code, 200)

    def test_auth_replacement_requests_keep_budget_and_decode_final_body(self):
        class ReplaceRequest(httpx2.Auth):
            def auth_flow(self, request):
                response = yield request
                if response.status_code == 401:
                    response = yield httpx2.Request("GET", request.url)
                    if response.status_code == 401:
                        yield request

        for oversized in (False, True):
            for asynchronous in (False, True):
                with self.subTest(oversized=oversized, asynchronous=asynchronous):
                    calls = []

                    def handle(request):
                        calls.append(request)
                        if len(calls) == 1:
                            return httpx2.Response(401, content=b"")
                        if oversized and len(calls) == 2:
                            return httpx2.Response(401, stream=httpx2.ByteStream(b"x" * 102400))
                        return httpx2.Response(200, stream=httpx2.ByteStream(b"{}"))

                    client = Client(
                        base_url="https://example.test",
                        max_response_bytes=16,
                        httpx_args={"transport": httpx2.MockTransport(handle), "auth": ReplaceRequest()},
                    )
                    if asynchronous:

                        async def run():
                            async with client:
                                if oversized:
                                    with self.assertRaisesRegex(ValueError, "response.*limit"):
                                        await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                                else:
                                    result = await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)
                                    self.assertEqual(result.status_code, 200)
                                    self.assertEqual(result.content, b"{}")

                        asyncio.run(run())
                    else:
                        with client:
                            if oversized:
                                with self.assertRaisesRegex(ValueError, "response.*limit"):
                                    get_api_v1_admin_openapi_json.sync_detailed(client=client)
                            else:
                                result = get_api_v1_admin_openapi_json.sync_detailed(client=client)
                                self.assertEqual(result.status_code, 200)
                                self.assertEqual(result.content, b"{}")
                    self.assertEqual(len(calls), 2)

    def test_concurrent_sdk_budgets_are_isolated_on_shared_async_client(self):
        async def handle(request):
            await asyncio.sleep(0)
            return httpx2.Response(200, json={"padding": "x" * 20})

        async def run():
            async with httpx2.AsyncClient(
                base_url="https://example.test", transport=httpx2.MockTransport(handle)
            ) as underlying:
                small = Client(base_url="https://example.test", max_response_bytes=16).set_async_httpx_client(
                    underlying
                )
                large = Client(base_url="https://example.test", max_response_bytes=64).set_async_httpx_client(
                    underlying
                )

                async def call(client):
                    try:
                        return (await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)).status_code
                    except ValueError:
                        return "limited"

                self.assertEqual(await asyncio.gather(call(small), call(large)), ["limited", 200])
                self.assertEqual((await underlying.get("/")).status_code, 200)

        asyncio.run(run())

    def test_completed_sdk_budget_does_not_limit_later_callback_task(self):
        async def run():
            released = asyncio.Event()
            pending = []

            async def response_hook(response):
                if response.request.url.path == "/api/v1/admin/openapi.json":

                    async def later():
                        await released.wait()
                        return await underlying.get("/background")

                    pending.append(asyncio.create_task(later()))

            def handle(request):
                return httpx2.Response(200, content=b"{}" if request.url.path != "/background" else b"x" * 64)

            async with httpx2.AsyncClient(
                base_url="https://example.test",
                transport=httpx2.MockTransport(handle),
                event_hooks={"response": [response_hook]},
            ) as underlying:
                client = Client(base_url="https://example.test", max_response_bytes=16).set_async_httpx_client(
                    underlying
                )
                self.assertEqual((await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)).status_code, 200)
                released.set()
                self.assertEqual((await pending[0]).status_code, 200)

        asyncio.run(run())

    def test_resending_completed_sdk_request_does_not_reuse_budget(self):
        async def run():
            captured = []

            async def capture(request):
                captured.append(request)

            def handle(request):
                return httpx2.Response(200, content=b"{}" if len(captured) == 1 else b"x" * 64)

            async with httpx2.AsyncClient(
                base_url="https://example.test",
                transport=httpx2.MockTransport(handle),
                event_hooks={"request": [capture]},
            ) as underlying:
                client = Client(base_url="https://example.test", max_response_bytes=2).set_async_httpx_client(
                    underlying
                )
                self.assertEqual((await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)).content, b"{}")
                response = await underlying.send(captured[0])
                self.assertIs(captured[0], captured[1])
                self.assertEqual(response.content, b"x" * 64)

        asyncio.run(run())

    def test_unrelated_hook_requests_do_not_inherit_sdk_budget(self):
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):

                def handle(request):
                    return httpx2.Response(200, content=b"x" * 64 if request.url.path == "/telemetry" else b"{}")

                if asynchronous:

                    async def run():
                        async def hook(response):
                            if response.request.url.path != "/telemetry":
                                self.assertEqual((await underlying.get("/telemetry")).status_code, 200)

                        async with httpx2.AsyncClient(
                            base_url="https://example.test",
                            transport=httpx2.MockTransport(handle),
                            event_hooks={"response": [hook]},
                        ) as underlying:
                            client = Client(
                                base_url="https://example.test", max_response_bytes=16
                            ).set_async_httpx_client(underlying)
                            self.assertEqual(
                                (await get_api_v1_admin_openapi_json.asyncio_detailed(client=client)).status_code, 200
                            )

                    asyncio.run(run())
                else:

                    def hook(response):
                        if response.request.url.path != "/telemetry":
                            self.assertEqual(underlying.get("/telemetry").status_code, 200)

                    with httpx2.Client(
                        base_url="https://example.test",
                        transport=httpx2.MockTransport(handle),
                        event_hooks={"response": [hook]},
                    ) as underlying:
                        client = Client(base_url="https://example.test", max_response_bytes=16).set_httpx_client(
                            underlying
                        )
                        self.assertEqual(get_api_v1_admin_openapi_json.sync_detailed(client=client).status_code, 200)

    def test_response_limit_must_be_positive(self):
        for limit in (0, -1, True, None):
            with self.assertRaises(ValueError):
                Client(base_url="https://example.test", max_response_bytes=limit)

    def test_default_max_response_bytes_is_64_mib(self):
        expected = 64 * 1024 * 1024
        self.assertEqual(Client(base_url="https://example.test").max_response_bytes, expected)
        self.assertEqual(
            AuthenticatedClient(base_url="https://example.test", token="secret").max_response_bytes,
            expected,
        )
