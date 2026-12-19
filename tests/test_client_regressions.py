import base64
import asyncio
import pickle
import ssl
import unittest
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from threading import Event
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import (
    delete_api_v1_admin_hooks_name,
    delete_groups_name,
    get_api_v1_admin_info,
    get_config_versions_v,
    post_auth_cache_flush,
    post_keys_id_rotate,
)
from busbar_admin.errors import UnexpectedStatus
from busbar_admin.models.rotated_key_view import RotatedKeyView
from busbar_admin.types import Response
from tests.wire_fixtures import error_body, key_metadata


class ClientRegressions(unittest.TestCase):
    def test_credentials_not_in_repr(self):
        client = AuthenticatedClient(
            base_url="https://example.test",
            token="private-token",
            headers={"x-key": "private-header"},
            cookies={"session": "private-cookie"},
        )
        for secret in ("private-token", "private-header", "private-cookie"):
            self.assertNotIn(secret, repr(client))
        key = RotatedKeyView.from_dict({**key_metadata(), "token": "private-key"})
        self.assertNotIn("private-key", repr(key))
        self.assertEqual(key.to_dict()["token"], "private-key")
        response = Response(200, b"private-body", {"x-key": "private-header"}, key)
        for secret in ("private-body", "private-header", "private-key"):
            self.assertNotIn(secret, repr(response))

    def test_builders_do_not_mutate_existing_transports(self):
        for cls in (Client, AuthenticatedClient):
            kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
            client = cls(
                base_url="https://example.test",
                headers={"x-id": "old"},
                cookies={"session": "old"},
                timeout=httpx2.Timeout(3),
                **kwargs,
            )
            sync = client.get_httpx_client()
            async_client = client.get_async_httpx_client()
            changed = (
                client.with_headers({"x-id": "new"}).with_cookies({"session": "new"}).with_timeout(httpx2.Timeout(8))
            )
            for transport in (sync, async_client):
                self.assertEqual(transport.headers["x-id"], "old")
                self.assertEqual(transport.cookies["session"], "old")
                self.assertEqual(transport.timeout.read, 3)
            changed_sync = changed.get_httpx_client()
            changed_async = changed.get_async_httpx_client()
            for transport in (changed_sync, changed_async):
                self.assertEqual(transport.headers["x-id"], "new")
                self.assertEqual(transport.cookies["session"], "new")
                self.assertEqual(transport.timeout.read, 8)
            changed_sync.close()
            asyncio.run(changed_async.aclose())
            sync.close()
            asyncio.run(async_client.aclose())

    def test_default_timeout_and_explicit_disable(self):
        for cls in (Client, AuthenticatedClient):
            auth = {"token": "token"} if cls is AuthenticatedClient else {}
            for options, expected in (({}, httpx2.Timeout(30.0)), ({"timeout": None}, httpx2.Timeout(None))):
                with self.subTest(client=cls, options=options):
                    client = cls(base_url="https://example.test", **auth, **options)
                    sync = client.get_httpx_client()
                    async_client = client.get_async_httpx_client()
                    self.addCleanup(sync.close)
                    self.addCleanup(lambda transport=async_client: asyncio.run(transport.aclose()))
                    self.assertEqual(sync.timeout, expected)
                    self.assertEqual(async_client.timeout, expected)

    def test_verify_ssl_defaults_on_and_is_forwarded_to_both_transports(self):
        context = ssl.create_default_context()
        for cls in (Client, AuthenticatedClient):
            auth = {"token": "token"} if cls is AuthenticatedClient else {}
            for options, expected in (({}, True), ({"verify_ssl": False}, False), ({"verify_ssl": context}, context)):
                with self.subTest(client=cls.__name__, options=options):
                    client = cls(base_url="https://example.test", **auth, **options)
                    with (
                        patch("busbar_admin.client.httpx2.Client", wraps=httpx2.Client) as sync_ctor,
                        patch("busbar_admin.client.httpx2.AsyncClient", wraps=httpx2.AsyncClient) as async_ctor,
                    ):
                        sync = client.get_httpx_client()
                        async_client = client.get_async_httpx_client()
                    self.addCleanup(sync.close)
                    self.addCleanup(lambda transport=async_client: asyncio.run(transport.aclose()))
                    sync_ctor.assert_called_once()
                    async_ctor.assert_called_once()
                    self.assertIs(sync_ctor.call_args.kwargs["verify"], expected)
                    self.assertIs(async_ctor.call_args.kwargs["verify"], expected)

    def test_timeout_docstrings_describe_transport_timeout_phases(self):
        for documented in (
            Client, AuthenticatedClient, get_api_v1_admin_info.sync,
            get_api_v1_admin_info.sync_detailed, get_api_v1_admin_info.asyncio,
            get_api_v1_admin_info.asyncio_detailed,
        ):
            with self.subTest(documented=documented.__name__):
                doc = " ".join(documented.__doc__.lower().split())
                for phase in ("connect", "read", "write", "pool"):
                    self.assertIn(phase, doc)
                self.assertNotIn("longer than client.timeout", doc)

    def test_unexpected_status_docstring_explains_default_response_parsing(self):
        doc = " ".join(UnexpectedStatus.__doc__.split())
        self.assertIn("when raise_on_unexpected_status is True", doc)
        self.assertIn("A declared default response parser handles undocumented status codes when parsing succeeds", doc)
        self.assertIn("if no default parser is declared or if the default parser fails", doc)

    def test_unexpected_status_pickle_round_trip(self):
        err = UnexpectedStatus(599, b"private-body")
        restored = pickle.loads(pickle.dumps(err))
        self.assertIsInstance(restored, UnexpectedStatus)
        self.assertEqual((restored.status_code, restored.content), (err.status_code, err.content))
        self.assertEqual(str(restored), str(err))

    def test_nonstandard_status_obeys_error_policy(self):
        response = httpx2.Response(599, content=b"private-body")
        client = Client(base_url="https://example.test")
        result = get_api_v1_admin_info._build_response(client=client, response=response)
        self.assertEqual(result.status_code, 599)
        self.assertIsNone(result.parsed)
        client.raise_on_unexpected_status = True
        with self.assertRaises(UnexpectedStatus) as raised:
            get_api_v1_admin_info._build_response(client=client, response=response)
        self.assertEqual(raised.exception.content, b"private-body")
        self.assertNotIn("private-body", str(raised.exception))

    def test_nonstandard_status_preserves_a_valid_default_error(self):
        response = httpx2.Response(599, json=error_body("future_code", "Unavailable"))
        for strict in (False, True):
            client = Client(base_url="https://example.test", raise_on_unexpected_status=strict)
            result = get_api_v1_admin_info._build_response(client=client, response=response)
            self.assertEqual(result.status_code, 599)
            self.assertEqual(result.parsed.error.code, "future_code")

    def test_nonstandard_status_malformed_default_obeys_error_policy(self):
        for body in ({"error": {}}, error_body(42, "invalid code"), [], None):
            response = httpx2.Response(599, json=body)
            client = Client(base_url="https://example.test")
            self.assertIsNone(get_api_v1_admin_info._build_response(client=client, response=response).parsed)
            client.raise_on_unexpected_status = True
            with self.assertRaises(UnexpectedStatus):
                get_api_v1_admin_info._build_response(client=client, response=response)

    def test_dot_path_segments_remain_resource_names(self):
        for name in (".", ".."):
            kwargs = delete_api_v1_admin_hooks_name._get_kwargs(name)
            request = httpx2.Request(kwargs["method"], "https://example.test" + kwargs["url"])
            self.assertEqual(request.url.raw_path, b"/api/v1/admin/hooks/" + b"%2E" * len(name))

    def test_required_path_parameter_cannot_be_empty(self):
        def handle(request):
            self.fail("An empty path parameter must be rejected before sending a request")

        client = AuthenticatedClient(
            base_url="https://example.test",
            token="token",
            httpx_args={"transport": httpx2.MockTransport(handle)},
        )
        with self.assertRaisesRegex(ValueError, "^path parameter name must not be empty$"):
            delete_api_v1_admin_hooks_name.sync_detailed("", client=client)
        with self.assertRaisesRegex(ValueError, "^path parameter name must not be empty$"):
            asyncio.run(delete_api_v1_admin_hooks_name.asyncio_detailed("", client=client))

    def test_invalid_path_parameter_types_are_rejected_before_transport(self):
        def handle(request):
            self.fail("An invalid path parameter must be rejected before sending a request")

        with AuthenticatedClient(
            base_url="https://admin.test", token="secret", httpx_args={"transport": httpx2.MockTransport(handle)}
        ) as client:
            with self.assertRaisesRegex(TypeError, "path parameter name must be a string"):
                delete_groups_name.sync(client=client, name=None)
            for value in (True, "1", None):
                with self.subTest(value=value), self.assertRaisesRegex(TypeError, "path parameter v must be an integer"):
                    get_config_versions_v.sync(client=client, v=value)

    def test_constrained_idempotency_keys_are_validated_without_echo(self):
        for key in ("", "a" * 129, "private key", "private/key", "private\n", "privaté"):
            with self.subTest(key=key):
                with self.assertRaisesRegex(ValueError, "Idempotency-Key") as raised:
                    delete_groups_name._get_kwargs("group", idempotency_key=key)
                if key:
                    self.assertNotIn(key, str(raised.exception))
        with self.assertRaisesRegex(TypeError, "Idempotency-Key"):
            post_auth_cache_flush._get_kwargs(idempotency_key=b"private")

        self.assertNotIn("Idempotency-Key", delete_groups_name._get_kwargs("group")["headers"])
        for key in ("a", "Az09._:-" * 16):
            kwargs = post_auth_cache_flush._get_kwargs(idempotency_key=key)
            self.assertEqual(kwargs["headers"]["Idempotency-Key"], key)

        # Key rotation declares a plain string without the replay key constraints.
        kwargs = post_keys_id_rotate._get_kwargs("key", idempotency_key="legacy key")
        self.assertEqual(kwargs["headers"]["Idempotency-Key"], "legacy key")

    def test_bodyless_cache_flush_omits_content_type(self):
        def handle(request):
            self.assertNotIn("content-type", request.headers)
            self.assertEqual(request.content, b"")
            return httpx2.Response(400, json=error_body("invalid_request", "flush rejected"))

        with AuthenticatedClient(
            base_url="https://admin.test", token="secret", httpx_args={"transport": httpx2.MockTransport(handle)}
        ) as client:
            self.assertIsNotNone(post_auth_cache_flush.sync(client=client))

    def test_authorization_is_stripped_on_same_host_scheme_change(self):
        def handle(request):
            if request.url.scheme == "http":
                self.assertEqual(request.headers["Authorization"], "Bearer token")
                return httpx2.Response(302, headers={"Location": "https://example.test/"})
            self.assertNotIn("Authorization", request.headers)
            return httpx2.Response(204)

        with Client(
            base_url="http://example.test",
            headers={"Authorization": "Bearer token"},
            follow_redirects=True,
            httpx_args={"transport": httpx2.MockTransport(handle)},
        ) as client:
            self.assertEqual(client.get_httpx_client().get("/").status_code, 204)

    def assertRejectedWithoutEcho(self, client, value):
        for build in (client.get_httpx_client, client.get_async_httpx_client):
            with self.assertRaises(ValueError) as raised:
                build()
            for rendered in (str(raised.exception), repr(raised.exception)):
                for echoed in (value.strip(), repr(value)[1:-1]):
                    if echoed:
                        self.assertNotIn(echoed, rendered)

    def test_invalid_credentials_are_rejected_without_echo(self):
        for token in ("", "secret\nvalue", "secret\x00value", "secret\x7fvalue", "secret-trailing ", "secret token"):
            with self.subTest(token=token):
                client = AuthenticatedClient(base_url="https://example.test", token=token)
                self.assertRejectedWithoutEcho(client, token)
        for prefix in ("Bearer\r\nX-Evil: 1", "Bear\x00er", "B\u00e9arer", "Bear er", "Bearer\x7f"):
            with self.subTest(prefix=prefix):
                client = AuthenticatedClient(base_url="https://example.test", token="private-token", prefix=prefix)
                self.assertRejectedWithoutEcho(client, prefix)
        for bad_header in ("", "X Bad", "X-Bad:Header", "X-B\u00e4d", "X-Bad\r\nX-Evil"):
            with self.subTest(auth_header_name=bad_header):
                client = AuthenticatedClient(
                    base_url="https://example.test", token="private-token", auth_header_name=bad_header
                )
                self.assertRejectedWithoutEcho(client, bad_header)

    def test_caller_supplied_credential_headers_are_rejected_without_echo(self):
        for header in ("Authorization", "x-admin-token", "X-Admin-Token"):
            for value in ("Bearer secret\n", " secret", "secret ", "secret\x00value", "secret\x7fvalue", "s\u00e9cret"):
                clients = (
                    Client(base_url="https://example.test", headers={header: value}),
                    Client(base_url="https://example.test").with_headers({header: value}),
                    AuthenticatedClient(
                        base_url="https://example.test",
                        token="private-token",
                        auth_header_name="x-custom-auth",
                        headers={header: value},
                    ),
                )
                for client in clients:
                    with self.subTest(header=header, value=value, client=type(client).__name__):
                        self.assertRejectedWithoutEcho(client, value)
        # The SDK's own auth header replaces a caller-supplied entry of the same name.
        client = AuthenticatedClient(
            base_url="https://example.test", token="private-token", headers={"authorization": "stale\n"}
        )
        self.assertEqual(client.get_httpx_client().headers["authorization"], "Bearer private-token")
        client.get_httpx_client().close()

    def test_admin_headers_stripped_on_scheme_only_redirect(self):
        seen = []

        def handle(request):
            seen.append(request)
            if request.url.scheme == "https":
                return httpx2.Response(302, headers={"location": "http://example.test:8443/"})
            return httpx2.Response(200)

        for header in ("authorization", "x-admin-token", "x-custom-auth"):
            with self.subTest(header=header):
                seen.clear()
                client = AuthenticatedClient(
                    base_url="https://example.test:8443",
                    token="private-token",
                    prefix="",
                    auth_header_name=header,
                    follow_redirects=True,
                    httpx_args={"transport": httpx2.MockTransport(handle)},
                )
                with client:
                    client.get_httpx_client().get("/")
                self.assertEqual(len(seen), 2)
                self.assertEqual((seen[1].url.scheme, seen[1].url.port), ("http", 8443))
                self.assertEqual(seen[0].headers[header], "private-token")
                self.assertNotIn(header, seen[1].headers)

    def test_admin_headers_stripped_on_port_change_redirect(self):
        seen = []

        def handle(request):
            seen.append(request)
            if request.url.port == 8443:
                return httpx2.Response(302, headers={"location": "https://example.test:9443/"})
            return httpx2.Response(200)

        for header in ("authorization", "x-admin-token"):
            with self.subTest(header=header):
                seen.clear()
                client = AuthenticatedClient(
                    base_url="https://example.test:8443",
                    token="private-token",
                    prefix="",
                    auth_header_name=header,
                    follow_redirects=True,
                    httpx_args={"transport": httpx2.MockTransport(handle)},
                )
                with client:
                    client.get_httpx_client().get("/")
                self.assertEqual(seen[0].headers[header], "private-token")
                self.assertNotIn(header, seen[1].headers)

    def test_custom_token_does_not_follow_cross_origin_redirect(self):
        seen = []

        def handle(request):
            seen.append(request)
            if request.url.host == "example.test":
                return httpx2.Response(302, headers={"location": "https://other.test/"})
            return httpx2.Response(200)

        client = AuthenticatedClient(
            base_url="https://example.test",
            token="private-token",
            prefix="",
            auth_header_name="x-custom-auth",
            headers={"X-Admin-Token": "caller-token", "Proxy-Authorization": "Basic " + base64.b64encode(b"user:pass").decode("ascii")},
            follow_redirects=True,
            httpx_args={"transport": httpx2.MockTransport(handle)},
        )
        with client:
            client.get_httpx_client().get("/")
        self.assertEqual(seen[0].headers["x-custom-auth"], "private-token")
        self.assertEqual(seen[0].headers["x-admin-token"], "caller-token")
        self.assertEqual(seen[0].headers["proxy-authorization"], "Basic " + base64.b64encode(b"user:pass").decode("ascii"))
        self.assertNotIn("x-custom-auth", seen[1].headers)
        self.assertNotIn("x-admin-token", seen[1].headers)
        self.assertNotIn("proxy-authorization", seen[1].headers)

    def test_async_redirect_guard_preserves_same_origin_and_user_hooks(self):
        seen = []
        hook_headers = []

        def handle(request):
            seen.append(request)
            if request.url.path == "/":
                return httpx2.Response(302, headers={"location": "/next"})
            if request.url.path == "/next":
                return httpx2.Response(302, headers={"location": "https://other.test/final"})
            return httpx2.Response(200)

        async def observe(request):
            hook_headers.append(request.headers.get("x-admin-token"))

        hooks = {"request": [observe]}
        client = AuthenticatedClient(
            base_url="https://example.test",
            token="private-token",
            prefix="",
            auth_header_name="x-admin-token",
            follow_redirects=True,
            httpx_args={"transport": httpx2.MockTransport(handle), "event_hooks": hooks},
        )

        async def run():
            async with client:
                await client.get_async_httpx_client().get("/")

        asyncio.run(run())
        self.assertEqual(hook_headers, ["private-token", "private-token", "private-token"])
        self.assertEqual(hooks, {"request": [observe]})
        self.assertEqual(seen[0].headers["x-admin-token"], "private-token")
        self.assertEqual(seen[1].headers["x-admin-token"], "private-token")
        self.assertNotIn("x-admin-token", seen[-1].headers)

    def test_sync_redirect_guard_preserves_same_origin_and_strips_cross_origin(self):
        seen = []

        def handle(request):
            seen.append(request)
            if request.url.path == "/":
                return httpx2.Response(302, headers={"location": "/next"})
            if request.url.path == "/next":
                return httpx2.Response(302, headers={"location": "https://other.test/final"})
            return httpx2.Response(200)

        client = AuthenticatedClient(
            base_url="https://example.test",
            token="private-token",
            prefix="",
            auth_header_name="x-admin-token",
            follow_redirects=True,
            httpx_args={"transport": httpx2.MockTransport(handle)},
        )
        with client:
            client.get_httpx_client().get("/")

        self.assertEqual(len(seen), 3)
        self.assertEqual(seen[0].headers["x-admin-token"], "private-token")
        self.assertEqual(seen[1].headers["x-admin-token"], "private-token")
        self.assertNotIn("x-admin-token", seen[-1].headers)

    def test_auth_header_overrides_case_insensitive_existing_header(self):
        client = AuthenticatedClient(
            base_url="https://example.test", token="new-token", headers={"authorization": "old-token"}
        )
        with client:
            self.assertEqual(client.get_httpx_client().headers.get_list("authorization"), ["Bearer new-token"])

    def test_with_headers_replaces_existing_headers_case_insensitively(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                kwargs = {"token": "private-token"} if cls is AuthenticatedClient else {}
                client = cls(
                    base_url="https://example.test",
                    headers={"x-admin-token": "old-token", "X-Keep": "yes"},
                    **kwargs,
                )
                updated = client.with_headers({"X-Admin-Token": "new-token"})
                self.assertEqual(updated._headers, {"X-Keep": "yes", "X-Admin-Token": "new-token"})
                with updated:
                    httpx_headers = updated.get_httpx_client().headers
                    self.assertEqual(httpx_headers.get_list("x-admin-token"), ["new-token"])
                    self.assertEqual(httpx_headers.get_list("x-keep"), ["yes"])

    def test_builders_reject_implicitly_discarding_manual_transports(self):
        client = Client(base_url="https://original.test")
        with httpx2.Client(base_url="https://custom.test") as custom:
            client.set_httpx_client(custom)
            for build in (
                lambda: client.with_headers({"x-id": "new"}),
                lambda: client.with_cookies({"session": "new"}),
                lambda: client.with_timeout(httpx2.Timeout(4)),
            ):
                with self.assertRaisesRegex(ValueError, "manually supplied"):
                    build()
            self.assertIs(client.get_httpx_client(), custom)

    def test_builders_reject_live_transports_and_mounts(self):
        transport = httpx2.MockTransport(lambda request: httpx2.Response(200))
        for args in ({"transport": transport}, {"mounts": {"all://": transport}}):
            client = Client(base_url="https://example.test", httpx_args=args)
            for build in (lambda: client.with_timeout(httpx2.Timeout(1)),
                          lambda: client.with_headers({}), lambda: client.with_cookies({})):
                with self.assertRaisesRegex(ValueError, "live transport or mounts"):
                    build()

    def test_redirect_body_stays_on_configured_origin(self):
        for asynchronous in (False, True):
            for destination in ("https://example.test:443/final", "https://example.test:8443/final"):
                with self.subTest(asynchronous=asynchronous, destination=destination):
                    seen = []

                    def handle(request):
                        seen.append((request.url, request.content))
                        if request.url.path == "/start":
                            return httpx2.Response(307, headers={"location": destination})
                        return httpx2.Response(200)

                    client = AuthenticatedClient(
                        base_url="https://example.test", token="dummy", follow_redirects=True,
                        httpx_args={"transport": httpx2.MockTransport(handle)},
                    )
                    kwargs = {"method": "PUT", "url": "/start", "json": {"settings": {"secret": "dummy"}}}
                    foreign = ":8443" in destination

                    async def run():
                        async with client:
                            if foreign:
                                with self.assertRaisesRegex(ValueError, "body across origins"):
                                    await client._async_request(kwargs)
                            else:
                                self.assertEqual((await client._async_request(kwargs)).status_code, 200)

                    if asynchronous:
                        asyncio.run(run())
                    else:
                        with client:
                            if foreign:
                                with self.assertRaisesRegex(ValueError, "body across origins"):
                                    client._request(kwargs)
                            else:
                                self.assertEqual(client._request(kwargs).status_code, 200)
                    self.assertEqual([url.path for url, body in seen], ["/start"] if foreign else ["/start", "/final"])
                    self.assertTrue(all(body == b'{"settings":{"secret":"dummy"}}' for url, body in seen))

    def test_origin_guard_runs_after_request_hooks(self):
        for asynchronous in (False, True):
            seen = []

            def change_destination(request):
                request.url = httpx2.URL("https://other.test/")

            async def async_change_destination(request):
                change_destination(request)

            def handle(request):
                seen.append(request)
                return httpx2.Response(200, json={})

            client = AuthenticatedClient(
                base_url="https://example.test", token="dummy", auth_header_name="x-admin-token",
                httpx_args={
                    "transport": httpx2.MockTransport(handle),
                    "event_hooks": {"request": [async_change_destination if asynchronous else change_destination]},
                },
            )

            async def run():
                async with client:
                    await client._async_request({"method": "GET", "url": "/"})

            with self.subTest(asynchronous=asynchronous):
                if asynchronous:
                    asyncio.run(run())
                else:
                    with client:
                        client._request({"method": "GET", "url": "/"})
                self.assertEqual(len(seen), 1)
                self.assertEqual(seen[0].url.host, "other.test")
                self.assertNotIn("x-admin-token", seen[0].headers)

    def test_failed_context_entry_allows_replacement(self):
        class FailingTransport(httpx2.MockTransport):
            def __enter__(self):
                raise RuntimeError("sync entry failure")

            async def __aenter__(self):
                raise RuntimeError("async entry failure")

        async def run(client, failed, fresh):
            with self.assertRaisesRegex(RuntimeError, "async entry failure"):
                async with client.set_async_httpx_client(failed):
                    self.fail("entered failing transport")
            async with client.set_async_httpx_client(fresh):
                self.assertIs(client.get_async_httpx_client(), fresh)
            self.assertTrue(fresh.is_closed)
            await failed.aclose()

        client = Client(base_url="https://example.test")
        handler = lambda request: httpx2.Response(200)
        failed = httpx2.Client(transport=FailingTransport(handler))
        fresh = httpx2.Client(transport=httpx2.MockTransport(handler))
        with self.assertRaisesRegex(RuntimeError, "sync entry failure"):
            with client.set_httpx_client(failed):
                self.fail("entered failing transport")
        with client.set_httpx_client(fresh):
            self.assertIs(client.get_httpx_client(), fresh)
        self.assertTrue(fresh.is_closed)
        failed.close()
        asyncio.run(run(
            client, httpx2.AsyncClient(transport=FailingTransport(handler)),
            httpx2.AsyncClient(transport=httpx2.MockTransport(handler)),
        ))

    def test_slow_sync_construction_does_not_hold_publication_locks(self):
        client = Client(base_url="https://example.test")
        ready = client.get_async_httpx_client()
        entered, release = Event(), Event()
        original = httpx2.Client
        replacement = original(transport=httpx2.MockTransport(lambda request: httpx2.Response(200)))
        candidates = []

        def construct(**kwargs):
            entered.set()
            if not release.wait(5):
                raise RuntimeError("fixture did not release construction")
            candidate = original(**kwargs)
            candidates.append(candidate)
            return candidate

        with patch("busbar_admin.client.httpx2.Client", side_effect=construct), ThreadPoolExecutor(3) as pool:
            first = pool.submit(client.get_httpx_client)
            try:
                self.assertTrue(entered.wait(5))
                self.assertIs(pool.submit(client.get_async_httpx_client).result(timeout=2), ready)
                pool.submit(client.set_httpx_client, replacement).result(timeout=2)
            finally:
                release.set()
            self.assertIs(first.result(timeout=5), replacement)
        self.assertTrue(candidates[0].is_closed)
        replacement.close()
        asyncio.run(ready.aclose())

    def test_manual_client_preserves_cross_origin_body_redirect(self):
        for asynchronous in (False, True):
            seen = []

            def handler(request):
                seen.append((request.url.host, request.read()))
                if request.url.host == "example.test":
                    return httpx2.Response(307, headers={"location": "https://other.test/next"})
                return httpx2.Response(200, json={"ok": True})

            sdk = Client(base_url="https://example.test")
            transport = httpx2.MockTransport(handler)
            if asynchronous:
                manual = httpx2.AsyncClient(base_url="https://example.test", follow_redirects=True, transport=transport)
                sdk.set_async_httpx_client(manual)

                async def run():
                    async with sdk:
                        return await sdk._async_request({"method": "POST", "url": "/write", "json": {"secret": "v"}})

                response = asyncio.run(run())
            else:
                manual = httpx2.Client(base_url="https://example.test", follow_redirects=True, transport=transport)
                sdk.set_httpx_client(manual)
                with sdk:
                    response = sdk._request({"method": "POST", "url": "/write", "json": {"secret": "v"}})
            with self.subTest(asynchronous=asynchronous):
                self.assertEqual(response.status_code, 200)
                self.assertEqual(seen, [("example.test", b'{"secret":"v"}'), ("other.test", b'{"secret":"v"}')])

    def test_constructor_does_not_modify_caller_headers(self):
        headers = {"x-id": "original"}
        client = AuthenticatedClient(base_url="https://example.test", token="private-token", headers=headers)
        client.get_httpx_client().close()
        self.assertEqual(headers, {"x-id": "original"})

    def test_buffered_sse_calls_apply_stream_read_timeout(self):
        from busbar_admin.api.default import get_audit_stream, get_records_stream

        seen_timeouts = []

        def handle(request):
            seen_timeouts.append(request.extensions.get("timeout"))
            return httpx2.Response(200, headers={"content-type": "text/event-stream"}, content=b":\n\n")

        with Client(base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}) as client:
            resp = get_audit_stream.sync_detailed(client=client)
            self.assertEqual(resp.status_code, 200)

        async def run():
            async with Client(
                base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}
            ) as client:
                resp = await get_records_stream.asyncio_detailed(client=client)
                self.assertEqual(resp.status_code, 200)

        asyncio.run(run())
        self.assertEqual(len(seen_timeouts), 2)
        for timeout in seen_timeouts:
            self.assertIsNotNone(timeout)
            self.assertGreaterEqual(timeout["read"], 90.0)

    def test_buffered_sse_calls_reject_non_event_stream_success(self):
        from busbar_admin.api.default import get_audit_stream, get_records_stream

        body = b"<html>sign in</html>"
        for headers in ({}, {"content-type": "text/html"}):
            for raise_on_unexpected_status in (False, True):
                with self.subTest(headers=headers, raise_on_unexpected_status=raise_on_unexpected_status):

                    def make_client(h=headers, strict=raise_on_unexpected_status):
                        transport = httpx2.MockTransport(lambda request: httpx2.Response(200, headers=h, content=body))
                        return Client(
                            base_url="https://example.test",
                            raise_on_unexpected_status=strict,
                            httpx_args={"transport": transport},
                        )

                    with make_client() as client:
                        with self.assertRaisesRegex(ValueError, "text/event-stream") as raised:
                            get_audit_stream.sync(client=client)
                    self.assertEqual(raised.exception.status_code, 200)
                    self.assertEqual(raised.exception.content, body)

                    async def run():
                        async with make_client() as client:
                            return await get_records_stream.asyncio_detailed(client=client)

                    with self.assertRaisesRegex(ValueError, "text/event-stream") as raised:
                        asyncio.run(run())
                    self.assertEqual(raised.exception.status_code, 200)
                    self.assertEqual(raised.exception.content, body)

    def test_invalid_utf8_success_body_error_does_not_echo_payload(self):
        body = b'{"token":"bb_live_secret_value","note":"\xe9"}'
        transport = httpx2.MockTransport(
            lambda request: httpx2.Response(200, headers={"content-type": "application/json"}, content=body)
        )
        with AuthenticatedClient(base_url="https://example.test", token="admin", httpx_args={"transport": transport}) as client:
            with self.assertRaisesRegex(ValueError, "not valid UTF-8") as raised:
                get_api_v1_admin_info.sync_detailed(client=client)
        self.assertNotIsInstance(raised.exception, UnicodeDecodeError)
        for rendered in (str(raised.exception), repr(raised.exception)):
            self.assertNotIn("bb_live_secret_value", rendered)
        self.assertEqual(raised.exception.status_code, 200)
        self.assertEqual(raised.exception.content, body)

    def test_unencodable_request_text_error_does_not_echo_body(self):
        def handle(request):
            raise AssertionError("an unencodable body must not reach the transport")

        for body in (
            {"secret": "plugin-secret-value", "path": "\udce9"},
            {"secret": "plugin-secret-value", "amount": Decimal("1.5"), "path": "\udce9"},
        ):
            with self.subTest(body=sorted(body)):
                with Client(base_url="https://example.test", httpx_args={"transport": httpx2.MockTransport(handle)}) as client:
                    with self.assertRaisesRegex(ValueError, "cannot be encoded as UTF-8") as raised:
                        client._request({"method": "POST", "url": "/write", "json": body})
                self.assertNotIsInstance(raised.exception, UnicodeEncodeError)
                for rendered in (str(raised.exception), repr(raised.exception)):
                    self.assertNotIn("plugin-secret-value", rendered)


if __name__ == "__main__":
    unittest.main()
