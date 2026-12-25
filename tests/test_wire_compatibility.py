import copy
import json
import unittest
from decimal import Decimal
from itertools import product
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import (
    delete_hooks_name_attachments_target,
    get_api_v1_admin_info,
    get_config_tree,
    get_hooks_name_schema,
    get_info,
    get_openapi_json,
    get_plugins_file_schema,
    get_usage,
    post_keys,
    post_keys_id_rotate,
    post_ledger_amend_rate_history,
    post_plugins_inspect,
    put_config_settings,
    put_hooks_name_attachments_target,
)
from busbar_admin.errors import UnexpectedStatus
from busbar_admin.models import (
    AmendRateHistoryReq,
    AuditEntry,
    AuditPageView,
    ConfigDocumentMutationView,
    ConfigSettingsView,
    CreateKeyReq,
    EngineIdentityProof,
    HookAttachRequest,
    HookView,
    InfoView,
    LedgerChainHead,
    PutConfigSettingsBodyType2,
    PutConfigSettingsConfigSettingsReplacement,
    RestartReq,
    UsageView,
)
from busbar_admin.models.inspect_plugin_req import InspectPluginReq
from busbar_admin.types import UNSET, to_standard_json
from tests.wire_fixtures import error_body, hook_metadata, key_metadata

INFO = {
    "version": "1.6.0",
    "api_revision": 1,
    "build": {
        "arch": "aarch64", "auth_modules": ["keys"], "hook_plugins": [], "plugins_loaded": [], "weighted_floor": True,
    },
    "incarnation": "a" * 32,
    "started_at_ms": 1700000000000,
    "config_generation": 3,
    "config_digest": "b" * 64,
    "warnings": [],
    "readiness": {"ready": True, "reasons": []},
    "crypto": {"validated_mode": False, "validation": None},
}
USAGE = {
    "window": {"start": 1700000000, "end": 1700000060},
    "as_of": 1700000060,
    "currency": "USD",
    "total": {"requests": 1, "spend_micros": 0, "classes": {"input": {"count": 7, "cost": 0}}},
    "by_member": [],
    "by_key": [],
    "by_key_truncated": False,
}
AUDIT_ENTRY = {
    "chain": "admin", "seq": 1, "ts": 1700000000, "action": "read", "resource": "config",
    "outcome": "applied", "principal": "admin", "prev_hash": "0" * 64, "hash": "1" * 64,
    "config_generation": None, "sections_changed": [], "request_id": None, "idempotency_key": None,
    "kind": None, "instance": None, "severity": "info", "message": "", "data": {},
}
AUDIT_PAGE = {
    "items": [AUDIT_ENTRY], "chains": [], "late": False, "late_rows": "0",
    "overflow": False, "missing": False, "next_cursor": None,
}
HOOK = {k: v for k, v in hook_metadata().items() if k not in {"default", "fires_at", "groups", "on_empty", "phase", "signals"}}
MALFORMED_ERROR_BODIES = (
    ("deeply nested", ("[" * 2000 + "]" * 2000).encode()),
    ("huge exponent", b'{"error": {"detail": 1e99999999999999999999}}'),
)


def sdk_with_handler(handler, *, raise_on_unexpected_status=False, headers=None):
    return AuthenticatedClient(
        base_url="https://example.test",
        token="dummy",
        headers=headers or {},
        httpx_args={"transport": httpx2.MockTransport(handler)},
        raise_on_unexpected_status=raise_on_unexpected_status,
    )


class WireCompatibility(unittest.IsolatedAsyncioTestCase):
    def test_response_string_patterns(self):
        proof = {"identity": "a" * 64, "public_key": "b" * 64, "signature": "c" * 128, "observed_at_ms": 1}
        head = {"hash": "d" * 64, "node": 1, "node_seq": 2}
        for model, payload, field, invalid in (
            (EngineIdentityProof, proof, "signature", "a"),
            (EngineIdentityProof, proof, "public_key", "A" * 64),
            (EngineIdentityProof, proof, "identity", "a" * 64 + "\n"),
            (LedgerChainHead, head, "hash", "g" * 64),
            (InfoView, {**INFO, "node_id": "node_" + "a" * 16}, "node_id", "a" * 16),
            (UsageView, {**USAGE, "rate_card_version": "f" * 40}, "rate_card_version", ""),
        ):
            with self.subTest(model=model.__name__, field=field):
                self.assertEqual(model.from_dict(payload).to_dict(), payload)
                with self.assertRaisesRegex(ValueError, field):
                    model.from_dict({**payload, field: invalid})

    def test_malformed_identity_proof_preserves_raw_response(self):
        proof = {"identity": "a" * 64, "public_key": "b" * 64, "signature": "c", "observed_at_ms": 1}
        body = json.dumps({**INFO, "engine_identity": proof}).encode()
        with sdk_with_handler(lambda request: httpx2.Response(200, content=body)) as client:
            with self.assertRaisesRegex(ValueError, "engine_identity") as caught:
                get_info.sync_detailed(client=client)
        self.assertEqual(caught.exception.status_code, 200)
        self.assertEqual(caught.exception.content, body)

    def test_legacy_fields_are_unset_and_absent_on_round_trip(self):
        cases = (
            (InfoView, INFO, ("deployment_id", "engine_identity", "node_id")),
            (UsageView, USAGE, ("rate_card_version",)),
            (AuditEntry, AUDIT_ENTRY, ("scheme",)),
            (AuditPageView, AUDIT_PAGE, (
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
            (InfoView, INFO, "deployment_id"),
            (UsageView, USAGE, "rate_card_version"),
            (HookView, HOOK, "on_empty"),
        ):
            with self.subTest(field=field):
                parsed = model.from_dict({**payload, field: None})
                self.assertIsNone(getattr(parsed, field))
                self.assertIsNone(parsed.to_dict()[field])
        self.assertEqual(AuditEntry.from_dict({**AUDIT_ENTRY, "scheme": 2}).to_dict()["scheme"], 2)
        self.assertEqual(HookView.from_dict({**HOOK, "groups": ["operators"]}).groups, ["operators"])

    async def test_engine_160_info_parses_the_current_wire_shape(self):
        def handle(request):
            self.assertEqual(request.method, "GET")
            self.assertEqual(request.url.path, "/api/v1/admin/info")
            return httpx2.Response(200, json=INFO)

        with sdk_with_handler(handle) as client:
            sync_result = get_api_v1_admin_info.sync(client=client)
        async with sdk_with_handler(handle) as client:
            async_result = await get_api_v1_admin_info.asyncio(client=client)
        for parsed in (sync_result, async_result, InfoView.from_dict(INFO)):
            self.assertIsInstance(parsed, InfoView)
            self.assertEqual(parsed.version, "1.6.0")
            self.assertEqual(parsed.api_revision, 1)
            self.assertEqual(parsed.started_at_ms, 1700000000000)
            self.assertEqual(parsed.config_generation, 3)
            self.assertTrue(parsed.readiness.ready)
            self.assertIsNone(parsed.crypto.validation)
            self.assertEqual(parsed.to_dict(), INFO)

    async def test_object_responses_reject_json_arrays(self):
        def handle(request):
            return httpx2.Response(200, json=[])

        for endpoint in (get_openapi_json, get_info):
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
        usage = result.total.classes["input"]
        self.assertIsInstance(usage.count, Decimal)
        self.assertEqual(usage.count, Decimal("9007199254740992.000001"))
        self.assertIs(type(usage.cost), int)
        self.assertEqual(result.to_dict()["total"]["classes"]["input"]["count"], usage.count)

    def test_openapi_documents_preserve_exact_decimals_and_export_standard_json(self):
        document = {"openapi": "3.1.0", "components": {"schemas": {"Rate": {"type": "number", "default": 0.5}}}}
        wire = b'{"openapi":"3.1.0","components":{"schemas":{"Rate":{"type":"number","default":9007199254740992.000001}}}}'
        with sdk_with_handler(lambda request: httpx2.Response(200, content=wire)) as client:
            exact_result = get_openapi_json.sync(client=client)
        self.assertEqual(
            exact_result.to_dict()["components"]["schemas"]["Rate"]["default"],
            Decimal("9007199254740992.000001"),
        )
        with sdk_with_handler(lambda request: httpx2.Response(200, json=document)) as client:
            result = get_openapi_json.sync(client=client)
        self.assertEqual(result.to_dict()["components"]["schemas"]["Rate"]["default"], Decimal("0.5"))
        for exported in (result.to_standard_json(), to_standard_json(result)):
            self.assertIs(type(exported["components"]["schemas"]["Rate"]["default"]), float)
            self.assertEqual(json.loads(json.dumps(exported)), document)

    def test_hook_and_plugin_schema_documents_preserve_exact_decimals_and_export_standard_json(self):
        hook = {"name": "example", "schema": {"type": "number", "default": 0.5}}
        trust = {"key_fingerprint": None, "keys_doc_version": None, "signature_present": False, "verdict": "unverified"}
        plugin = {**hook, "schema_error": None, "trust": trust, "source": "installed_archive"}
        cases = (
            (get_hooks_name_schema, {"name": "example"}, hook),
            (get_plugins_file_schema, {"file": "example.tar.gz"}, plugin),
            (post_plugins_inspect, {"body": InspectPluginReq(file="example.tar.gz", tarball_b64="AA==")}, plugin),
        )
        for endpoint, kwargs, payload in cases:
            with self.subTest(endpoint=endpoint.__name__):
                exact_wire = json.dumps(payload).replace("0.5", "9007199254740992.000001").encode()
                with sdk_with_handler(lambda request, raw=exact_wire: httpx2.Response(200, content=raw)) as client:
                    exact_result = endpoint.sync(client=client, **kwargs)
                self.assertEqual(exact_result.to_dict()["schema"]["default"], Decimal("9007199254740992.000001"))
                with sdk_with_handler(lambda request, data=payload: httpx2.Response(200, json=data)) as client:
                    result = endpoint.sync(client=client, **kwargs)
                self.assertEqual(result.to_dict()["schema"]["default"], Decimal("0.5"))
                for exported in (result.to_standard_json(), to_standard_json(result)):
                    self.assertIs(type(exported["schema"]["default"]), float)
                    self.assertEqual(json.loads(json.dumps(exported)), payload)

    async def test_usage_preserves_fractional_json_tokens(self):
        wire = json.dumps(USAGE).replace('"count": 7', '"count": 9007199254740992.000001').encode()

        def handle(request):
            return httpx2.Response(200, content=wire)

        with sdk_with_handler(handle) as client:
            self.assert_exact_usage(get_usage.sync(client=client))
        async with sdk_with_handler(handle) as client:
            self.assert_exact_usage(await get_usage.asyncio(client=client))

    async def test_decimal_request_serializes_as_exact_json_number(self):
        exact = Decimal("9007199254740992.000001")
        body = AmendRateHistoryReq.from_dict({
            "effective_from": 1700000000000, "effective_until": 1700000060000, "reason": "correction",
            "rates": [{"lane": "provider/model", "class": "input", "micro_per_unit": exact}],
        })
        self.assertIs(body.to_dict()["rates"][0]["micro_per_unit"], exact)

        def handle(request):
            self.assertEqual(request.headers["content-type"], "application/json")
            self.assertIn(b'"micro_per_unit":9007199254740992.000001', request.content)
            self.assertEqual(json.loads(request.content, parse_float=Decimal)["rates"][0]["micro_per_unit"], exact)
            return httpx2.Response(400, json=error_body("invalid_request", "fixture"))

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
        for status, (case, content) in product((502, 503, 401), MALFORMED_ERROR_BODIES):
            def handle(request):
                return httpx2.Response(status, content=content)

            with self.subTest(status=status, case=case):
                with sdk_with_handler(handle, raise_on_unexpected_status=True) as client:
                    with self.assertRaises(UnexpectedStatus) as sync_error:
                        get_info.sync_detailed(client=client)
                async with sdk_with_handler(handle, raise_on_unexpected_status=True) as client:
                    with self.assertRaises(UnexpectedStatus) as async_error:
                        await get_info.asyncio_detailed(client=client)
                for error in (sync_error.exception, async_error.exception):
                    self.assertEqual(error.status_code, status)
                    self.assertEqual(error.content, content)

    async def test_2xx_decode_failure_preserves_status_and_content_on_key_mint_and_rotate(self):
        # Malformed allowed_* grant field violates CreatedKeyView / RotatedKeyView grant schema after commit.
        mint_body = json.dumps({**key_metadata(), "token": "one-time-mint", "group_provisioned": False, "allowed_pools": "eu"}).encode()
        rotate_body = json.dumps({**key_metadata(), "token": "one-time-rotate", "allowed_pools": "eu"}).encode()

        for endpoint, status, raw_body, kwargs in (
            (post_keys, 201, mint_body, {"body": CreateKeyReq(name="k")}),
            (post_keys_id_rotate, 200, rotate_body, {"id": "key-1"}),
        ):
            with self.subTest(endpoint=endpoint.__name__):
                doc = " ".join(endpoint.sync_detailed.__doc__.split())
                self.assertIn("status_code", doc)
                self.assertIn("content", doc)

                def handle(_req, s=status, b=raw_body):
                    return httpx2.Response(s, content=b)

                with sdk_with_handler(handle) as client:
                    with self.assertRaises((ValueError, KeyError, TypeError)) as sync_exc:
                        endpoint.sync_detailed(client=client, **kwargs)
                async with sdk_with_handler(handle) as client:
                    with self.assertRaises((ValueError, KeyError, TypeError)) as async_exc:
                        await endpoint.asyncio_detailed(client=client, **kwargs)
                for err in (sync_exc.exception, async_exc.exception):
                    self.assertEqual(err.status_code, status)
                    self.assertEqual(err.content, raw_body)
                    self.assertNotIn("one-time-", str(err))

    async def test_200_deeply_nested_json_raises_value_error_not_recursion_error(self):
        nested = ("[" * 2000 + "]" * 2000).encode()
        with (
            patch("busbar_admin.types.json.loads", side_effect=RecursionError("maximum recursion depth exceeded")),
            sdk_with_handler(lambda _req: httpx2.Response(200, content=nested)) as client,
        ):
            with self.assertRaisesRegex(ValueError, "nested too deeply") as sync_exc:
                get_config_tree.sync_detailed(client=client)
        self.assertEqual(sync_exc.exception.status_code, 200)
        self.assertEqual(sync_exc.exception.content, nested)

        with sdk_with_handler(lambda _req: httpx2.Response(200, content=nested)) as client:
            with self.assertRaises((ValueError, TypeError)) as raw_exc:
                get_config_tree.sync_detailed(client=client)
        self.assertEqual(raw_exc.exception.status_code, 200)
        self.assertEqual(raw_exc.exception.content, nested)

    async def test_put_config_settings_instance_edit_requires_effective_headers(self):
        body = PutConfigSettingsBodyType2.from_dict({
            "instance_edit": {"kind": "hook", "id": "audit", "target_revision": "r1", "edit": {"remove": ["level"]}}
        })
        etag = '"dep_0123456789abcdef0123456789abcdef.3"'
        sent = []

        def handle(request):
            sent.append((request.headers.get_list("If-Match"), request.headers.get_list("Idempotency-Key")))
            return httpx2.Response(200, json={"applied": True, "config_version": 4, "settings": {}})

        for args, header in (
            ({}, "If-Match"),
            ({"idempotency_key": "edit-1"}, "If-Match"),
            ({"if_match": etag}, "Idempotency-Key"),
            ({"if_match": f"W/{etag}", "idempotency_key": "edit-1"}, "If-Match"),
            ({"if_match": "*", "idempotency_key": "edit-1"}, "If-Match"),
            ({"if_match": f"{etag}, {etag}", "idempotency_key": "edit-1"}, "If-Match"),
            ({"if_match": etag, "idempotency_key": "bad key"}, "Idempotency-Key"),
        ):
            with self.subTest(args=args):
                with sdk_with_handler(handle) as client, self.assertRaisesRegex(ValueError, header):
                    put_config_settings.sync(client=client, body=body, **args)
                async with sdk_with_handler(handle) as client:
                    with self.assertRaisesRegex(ValueError, header):
                        await put_config_settings.asyncio(client=client, body=body, **args)
        self.assertEqual(sent, [])

        defaults = {"if-match": etag, "idempotency-key": "edit-1"}
        with sdk_with_handler(handle, headers=defaults) as client:
            put_config_settings.sync(client=client, body=body)
        async with sdk_with_handler(handle, headers={**defaults, "idempotency-key": "other"}) as client:
            await put_config_settings.asyncio(client=client, body=body, idempotency_key="edit-1")
        self.assertEqual(sent, [([etag], ["edit-1"])] * 2)

    async def test_instance_edit_keeps_validated_headers_across_client_replacement(self):
        body = PutConfigSettingsBodyType2.from_dict({
            "instance_edit": {"kind": "hook", "id": "audit", "target_revision": "r1", "edit": {"remove": ["level"]}}
        })
        defaults = {"If-Match": '"original"', "Idempotency-Key": "edit-1"}
        sent = []

        def handle(request):
            sent.append((request.headers.get_list("If-Match"), request.headers.get_list("Idempotency-Key")))
            return httpx2.Response(200, json={"applied": True, "config_version": 4, "settings": {}})

        build = put_config_settings._build_kwargs
        for asynchronous in (False, True):
            with self.subTest(asynchronous=asynchronous):
                client = sdk_with_handler(handle, headers=defaults)
                factory = httpx2.AsyncClient if asynchronous else httpx2.Client
                replacement = factory(
                    base_url="https://example.test",
                    headers={"If-Match": '"other"'} if asynchronous else {},
                    transport=httpx2.MockTransport(handle),
                )
                sent.clear()

                def swap_after_validation(**kwargs):
                    result = build(**kwargs)
                    if asynchronous:
                        client.set_async_httpx_client(replacement)
                    else:
                        client.set_httpx_client(replacement)
                    return result

                with patch.object(put_config_settings, "_build_kwargs", swap_after_validation):
                    if asynchronous:
                        async with replacement, client:
                            await put_config_settings.asyncio(client=client, body=body)
                    else:
                        with replacement, client:
                            put_config_settings.sync(client=client, body=body)
                self.assertEqual(sent, [(['"original"'], ["edit-1"])])

    def test_put_config_settings_one_of_rejects_ambiguous_payload(self):
        req_body = PutConfigSettingsConfigSettingsReplacement()
        settings_payload = {"applied": True, "config_version": 1, "settings": {}}
        doc_payload = {"applied": True, "persisted": True, "config_version": 2, "configuration": {}}
        ambiguous_payload = {
            "applied": True,
            "config_version": 3,
            "settings": {},
            "persisted": True,
            "configuration": {},
        }

        with sdk_with_handler(lambda _req: httpx2.Response(200, json=settings_payload)) as client:
            self.assertIsInstance(put_config_settings.sync(client=client, body=req_body), ConfigSettingsView)
        with sdk_with_handler(lambda _req: httpx2.Response(200, json=doc_payload)) as client:
            self.assertIsInstance(put_config_settings.sync(client=client, body=req_body), ConfigDocumentMutationView)
        with sdk_with_handler(lambda _req: httpx2.Response(200, json=ambiguous_payload)) as client:
            with self.assertRaisesRegex(ValueError, "Ambiguous value") as exc:
                put_config_settings.sync_detailed(client=client, body=req_body)
        self.assertEqual(exc.exception.status_code, 200)

    async def test_hook_attachment_endpoints_send_if_match_header(self):
        etag = '"hook-etag-1"'
        seen: list[tuple[str, str, list[str], list[str]]] = []

        def handle(request):
            seen.append((
                request.method,
                request.url.path,
                request.headers.get_list("If-Match"),
                request.headers.get_list("Idempotency-Key"),
            ))
            return httpx2.Response(200, json=hook_metadata())

        attach_body = HookAttachRequest(position="last")
        with sdk_with_handler(handle) as client:
            put_res = put_hooks_name_attachments_target.sync(
                "audit",
                "llm.default",
                client=client,
                body=attach_body,
                if_match=etag,
                idempotency_key="attach-1",
            )
            del_res = delete_hooks_name_attachments_target.sync(
                "audit",
                "llm.default",
                client=client,
                if_match=etag,
                idempotency_key="detach-1",
            )
            put_unconditional = put_hooks_name_attachments_target.sync(
                "audit",
                "llm.default",
                client=client,
                body=attach_body,
            )
        async with sdk_with_handler(handle) as client:
            async_put = await put_hooks_name_attachments_target.asyncio(
                "audit",
                "llm.default",
                client=client,
                body=attach_body,
                if_match=etag,
            )
            async_del = await delete_hooks_name_attachments_target.asyncio(
                "audit",
                "llm.default",
                client=client,
                if_match=etag,
            )

        for result in (put_res, del_res, put_unconditional, async_put, async_del):
            self.assertIsInstance(result, HookView)
        self.assertEqual(
            seen,
            [
                ("PUT", "/api/v1/admin/hooks/audit/attachments/llm.default", [etag], ["attach-1"]),
                ("DELETE", "/api/v1/admin/hooks/audit/attachments/llm.default", [etag], ["detach-1"]),
                ("PUT", "/api/v1/admin/hooks/audit/attachments/llm.default", [], []),
                ("PUT", "/api/v1/admin/hooks/audit/attachments/llm.default", [etag], []),
                ("DELETE", "/api/v1/admin/hooks/audit/attachments/llm.default", [etag], []),
            ],
        )
