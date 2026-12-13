import copy
import json
import unittest
from decimal import Decimal
from itertools import product

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import (
    get_hooks_name_schema,
    get_info,
    get_ledger_openapi_json,
    get_openapi_json,
    get_plugins_file_schema,
    get_usage,
    post_ledger_amend_rate_history,
    post_plugins_inspect,
)
from busbar_admin.errors import UnexpectedStatus
from busbar_admin.models import AmendRateHistoryReq, AuditEntry, AuditPageView, HookView, InfoView, RestartReq, UsageView
from busbar_admin.models.inspect_plugin_req import InspectPluginReq
from busbar_admin.types import UNSET


# Required fields from the 1.5.3 schema (7449329).
INFO = {
    "version": "1.5.3",
    "build": {"auth_modules": [], "hook_plugins": [], "weighted_floor": False},
    "uptime_seconds": 30,
    "started_at": 1700000000,
    "topology": {"pools": 1, "models": 1, "providers": 1},
    "config_persistence": True,
    "config_version": 1,
}
USAGE = {
    "window": {"start": 1700000000, "end": 1700000060},
    "as_of": 1700000060,
    "currency": "USD",
    "total": {
        "tokens_input": 7,
        "tokens_output": 1,
        "tokens_cache_read": 0,
        "tokens_cache_creation": 0,
        "requests": 1,
        "spend_micros": 0,
    },
    "by_model": [],
    "by_key": [],
    "by_key_truncated": False,
}
AUDIT_ENTRY = {
    "seq": 1, "ts": 1700000000, "action": "read", "resource": "config",
    "outcome": "ok", "principal": "admin", "prev_hash": "0" * 64, "hash": "1" * 64,
}
HOOK = {
    "name": "example", "kind": "embedded", "transport": {"kind": "embedded", "target": None},
    "prompt": "none", "user": "none", "priority": 0, "at": None, "on_error": "reject",
    "timeout_ms": 1000, "settings_keys": [], "global": False,
}
MALFORMED_ERROR_BODIES = (
    ("deeply nested", ("[" * 2000 + "]" * 2000).encode()),
    ("huge exponent", b'{"error": {"detail": 1e99999999999999999999}}'),
)


def sdk_with_handler(handler, *, raise_on_unexpected_status=False):
    return AuthenticatedClient(
        base_url="https://example.test",
        token="dummy",
        httpx_args={"transport": httpx2.MockTransport(handler)},
        raise_on_unexpected_status=raise_on_unexpected_status,
    )


class WireCompatibility(unittest.IsolatedAsyncioTestCase):
    def test_legacy_fields_are_unset_and_absent_on_round_trip(self):
        cases = (
            (InfoView, INFO, ("process_boot_nonce",)),
            (UsageView, USAGE, ("rate_card_version",)),
            (AuditEntry, AUDIT_ENTRY, ("scheme",)),
            (AuditPageView, {"items": [AUDIT_ENTRY], "next_cursor": None}, (
                "complete", "retained_from", "retained_to", "retention_limit",
                "returned_from", "returned_to", "semantics", "truncated",
            )),
            (HookView, HOOK, ("default", "fires_at", "groups", "on_empty", "phase", "signals")),
        )
        for model, payload, omitted in cases:
            with self.subTest(model=model.__name__):
                parsed = model.from_dict(json.loads(json.dumps(payload)))
                for field in omitted:
                    self.assertIs(getattr(parsed, field), UNSET)
                self.assertEqual(parsed.to_dict(), payload)

    def test_explicit_null_and_present_additions_are_preserved(self):
        for model, payload, field in (
            (InfoView, INFO, "process_boot_nonce"),
            (UsageView, USAGE, "rate_card_version"),
            (HookView, HOOK, "on_empty"),
        ):
            with self.subTest(field=field):
                parsed = model.from_dict({**payload, field: None})
                self.assertIsNone(getattr(parsed, field))
                self.assertIsNone(parsed.to_dict()[field])
        self.assertEqual(AuditEntry.from_dict({**AUDIT_ENTRY, "scheme": 2}).to_dict()["scheme"], 2)
        self.assertEqual(HookView.from_dict({**HOOK, "groups": ["operators"]}).groups, ["operators"])

    async def test_version_discovery_reads_legacy_info(self):
        def handle(request):
            self.assertEqual(request.method, "GET")
            self.assertEqual(request.url.path, "/api/v1/admin/info")
            return httpx2.Response(200, json=INFO)

        with sdk_with_handler(handle) as client:
            sync_result = get_info.sync(client=client)
        async with sdk_with_handler(handle) as client:
            async_result = await get_info.asyncio(client=client)
        for parsed in (sync_result, async_result):
            self.assertEqual(parsed.version, "1.5.3")
            self.assertIs(parsed.process_boot_nonce, UNSET)

    async def test_object_responses_reject_json_arrays(self):
        def handle(request):
            return httpx2.Response(200, json=[])

        for endpoint in (get_openapi_json, get_ledger_openapi_json, get_info):
            with self.subTest(endpoint=endpoint.__name__):
                with sdk_with_handler(handle) as client, self.assertRaises(TypeError):
                    endpoint.sync(client=client)
                async with sdk_with_handler(handle) as client:
                    with self.assertRaises(TypeError):
                        await endpoint.asyncio(client=client)

    def test_copy_preserves_unset_fields(self):
        self.assertIs(copy.copy(UNSET), UNSET)
        self.assertIs(copy.deepcopy(UNSET), UNSET)
        copied = copy.deepcopy(RestartReq.from_dict({}))
        self.assertIs(copied.confirm, UNSET)
        self.assertEqual(copied.to_dict(), {})
        self.assertEqual(json.dumps(copied.to_dict()), "{}")

    def assert_exact_usage(self, result):
        self.assertIsInstance(result.total.tokens_input, Decimal)
        self.assertEqual(result.total.tokens_input, Decimal("9007199254740992.000001"))
        self.assertIs(type(result.total.tokens_output), int)
        self.assertEqual(result.to_dict()["total"]["tokens_input"], result.total.tokens_input)

    def test_openapi_documents_export_with_standard_json(self):
        document = {"openapi": "3.1.0", "components": {"schemas": {"Rate": {"type": "number", "default": 0.5}}}}
        for endpoint in (get_openapi_json, get_ledger_openapi_json):
            with self.subTest(endpoint=endpoint.__name__):
                with sdk_with_handler(lambda request: httpx2.Response(200, json=document)) as client:
                    result = endpoint.sync(client=client)
                exported = result.to_dict()
                self.assertIs(type(exported["components"]["schemas"]["Rate"]["default"]), float)
                self.assertEqual(json.loads(json.dumps(exported)), document)

    def test_hook_and_plugin_schema_documents_export_with_standard_json(self):
        hook = {"name": "example", "schema": {"type": "number", "default": 0.5}}
        plugin = {**hook, "schema_error": None, "trust": "signed", "source": "installed_archive"}
        cases = (
            (get_hooks_name_schema, {"name": "example"}, hook),
            (get_plugins_file_schema, {"file": "example.tar.gz"}, plugin),
            (post_plugins_inspect, {"body": InspectPluginReq(file="example.tar.gz", tarball_b64="AA==")}, plugin),
        )
        for endpoint, kwargs, payload in cases:
            with self.subTest(endpoint=endpoint.__name__):
                with sdk_with_handler(lambda request: httpx2.Response(200, json=payload)) as client:
                    result = endpoint.sync(client=client, **kwargs)
                exported = result.to_dict()
                self.assertIs(type(exported["schema"]["default"]), float)
                self.assertEqual(json.loads(json.dumps(exported)), payload)

    async def test_usage_preserves_fractional_json_tokens(self):
        wire = json.dumps(USAGE).replace('"tokens_input": 7', '"tokens_input": 9007199254740992.000001').encode()

        def handle(request):
            return httpx2.Response(200, content=wire)

        with sdk_with_handler(handle) as client:
            self.assert_exact_usage(get_usage.sync(client=client))
        async with sdk_with_handler(handle) as client:
            self.assert_exact_usage(await get_usage.asyncio(client=client))

    async def test_decimal_request_serializes_as_exact_json_number(self):
        exact = Decimal("9007199254740992.000001")
        body = AmendRateHistoryReq.from_dict({
            "effective_from": 1700000000, "reason": "correction",
            "rates": [{"lane": "provider/model", "class": "input", "micro_per_unit": exact}],
        })
        self.assertIs(body.to_dict()["rates"][0]["micro_per_unit"], exact)

        def handle(request):
            self.assertEqual(request.headers["content-type"], "application/json")
            self.assertIn(b'"micro_per_unit":9007199254740992.000001', request.content)
            self.assertEqual(json.loads(request.content, parse_float=Decimal)["rates"][0]["micro_per_unit"], exact)
            return httpx2.Response(400, json={"error": {"code": "invalid_request", "message": "fixture"}})

        with sdk_with_handler(handle) as client:
            self.assertEqual(post_ledger_amend_rate_history.sync_detailed(body=body, client=client).status_code, 400)
        async with sdk_with_handler(handle) as client:
            response = await post_ledger_amend_rate_history.asyncio_detailed(body=body, client=client)
            self.assertEqual(response.status_code, 400)

    async def test_documented_proxy_error_preserves_raw_response(self):
        content = b"<html>maintenance</html>"

        def handle(request):
            self.assertEqual(request.method, "GET")
            self.assertEqual(request.url.path, "/api/v1/admin/info")
            return httpx2.Response(503, headers={"retry-after": "10"}, content=content)

        def check(response):
            self.assertEqual(response.status_code, 503)
            self.assertEqual(response.headers["retry-after"], "10")
            self.assertEqual(response.content, content)
            self.assertIsNone(response.parsed)

        with sdk_with_handler(handle) as client:
            check(get_info.sync_detailed(client=client))
        async with sdk_with_handler(handle) as client:
            check(await get_info.asyncio_detailed(client=client))

    async def test_malformed_error_preserves_raw_response(self):
        for status, (case, content) in product((503, 502), MALFORMED_ERROR_BODIES):
            def handle(request):
                return httpx2.Response(status, content=content)

            with self.subTest(status=status, case=case):
                with sdk_with_handler(handle) as client:
                    sync_response = get_info.sync_detailed(client=client)
                async with sdk_with_handler(handle) as client:
                    async_response = await get_info.asyncio_detailed(client=client)
                for response in (sync_response, async_response):
                    self.assertEqual(response.status_code, status)
                    self.assertEqual(response.content, content)
                    self.assertIsNone(response.parsed)

    async def test_malformed_undocumented_error_raises_in_strict_mode(self):
        for case, content in MALFORMED_ERROR_BODIES:
            def handle(request):
                return httpx2.Response(502, content=content)

            with self.subTest(case=case):
                with sdk_with_handler(handle, raise_on_unexpected_status=True) as client:
                    with self.assertRaises(UnexpectedStatus) as sync_error:
                        get_info.sync_detailed(client=client)
                async with sdk_with_handler(handle, raise_on_unexpected_status=True) as client:
                    with self.assertRaises(UnexpectedStatus) as async_error:
                        await get_info.asyncio_detailed(client=client)
                for error in (sync_error.exception, async_error.exception):
                    self.assertEqual(error.status_code, 502)
                    self.assertEqual(error.content, content)
