import asyncio
import json
import subprocess
import sys
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import httpx2

from busbar_admin import AuthenticatedClient, Client
from busbar_admin.api.default import (
    get_audit_range,
    get_groups,
    get_hooks,
    get_info,
    get_keys,
    get_keys_id_usage,
    get_kinds_kind_instances_id_views_view,
    get_records,
    patch_hooks_name_settings,
    post_plugins,
)
from busbar_admin.models import (
    AmendRateHistoryReq,
    ConfigInputChildDefault,
    ConfigInputGroup,
    ConfigInputHook,
    ConfigInputHookKind,
    ConfigInputLimitType0,
    ConfigInputLimitType0Per,
    ConfigInputLimitType67,
    ConfigInputPlaneRoute,
    Describe,
    Error,
    HookAttachRequest,
    HookPositionWord,
    InstallPluginReq,
    PatchGroupsNameBody,
    PatchHooksNameSettingsBodyType0,
    PatchHooksNameSettingsBodyType0Edit,
    PatchHooksNameSettingsBodyType0EditSet,
    PatchHooksNameSettingsBodyType0Settings,
    PatchHooksNameSettingsBodyType1,
    PatchHooksNameSettingsBodyType1Edit,
    PatchHooksNameSettingsBodyType1EditSet,
    PatchHooksNameSettingsBodyType1Settings,
    PutConfigSettingsBodyType2InstanceEditEdit,
    PutConfigSettingsConfigDocumentModificationDocumentPatch,
    PutConfigSettingsConfigDocumentModificationDocumentPatchSet,
    SettingsModificationEdit,
    SettingsModificationEditSet,
    UnitRecord,
)
from busbar_admin.types import to_standard_json

ROOT = Path(__file__).resolve().parents[1]


class AstraLifecycleRegressions(unittest.TestCase):
    def test_m1_sync_normal_exit_defers_transport_exit_until_active_request_finishes(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                request_started = threading.Event()
                release_request = threading.Event()
                exits = []

                class LeaseTransport(httpx2.BaseTransport):
                    def __init__(self):
                        self.exited = False

                    def handle_request(self, request):
                        request_started.set()
                        if not release_request.wait(5):
                            raise RuntimeError("request was never released")
                        if self.exited:
                            raise RuntimeError("transport exited while request was active")
                        return httpx2.Response(200, content=b"{}")

                    def __enter__(self):
                        return self

                    def __exit__(self, exc_type, exc_val, exc_tb):
                        self.exited = True
                        exits.append((exc_type, exc_val, exc_tb))

                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                transport = LeaseTransport()
                sdk = cls(base_url="https://example.test", httpx_args={"transport": transport}, **kwargs)
                marker_err = ValueError("context body error")

                with ThreadPoolExecutor(max_workers=1) as pool:
                    try:
                        with self.assertRaises(ValueError):
                            with sdk:
                                pending = pool.submit(sdk._request, {"method": "GET", "url": "/"})
                                self.assertTrue(request_started.wait(5))
                                raise marker_err
                        self.assertFalse(transport.exited)
                        self.assertIsNone(sdk._client)
                    finally:
                        release_request.set()
                    self.assertEqual(pending.result(timeout=5).status_code, 200)

                self.assertTrue(transport.exited)
                self.assertEqual(len(exits), 1)
                self.assertIs(exits[0][0], ValueError)
                self.assertIs(exits[0][1], marker_err)

    def test_m2_cannot_reinstall_retired_sync_client_or_transport_after_failed_entry(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                mount_entering = threading.Event()
                request_started = threading.Event()
                release_request = threading.Event()

                class LeasePrimary(httpx2.BaseTransport):
                    def handle_request(self, request):
                        request_started.set()
                        if not release_request.wait(5):
                            raise RuntimeError("request was never released")
                        return httpx2.Response(200, content=b"{}")

                    def __enter__(self):
                        return self

                    def __exit__(self, *args):
                        pass

                class FailingMount(httpx2.BaseTransport):
                    def __enter__(self):
                        mount_entering.set()
                        if not request_started.wait(5):
                            raise RuntimeError("request never started")
                        raise ValueError("mount boom")

                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                primary = LeasePrimary()
                sdk = cls(
                    base_url="https://example.test",
                    httpx_args={"transport": primary, "mounts": {"https://m.test": FailingMount()}},
                    **kwargs,
                )
                original = sdk.get_httpx_client()

                with ThreadPoolExecutor(max_workers=2) as pool:
                    entering = pool.submit(sdk.__enter__)
                    self.assertTrue(mount_entering.wait(5))
                    req = pool.submit(sdk._request, {"method": "GET", "url": "/"})
                    try:
                        with self.assertRaisesRegex(ValueError, "mount boom"):
                            entering.result(timeout=5)
                        self.assertIn(original, sdk._displaced_clients)
                        with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                            sdk.set_httpx_client(original)
                        fresh_with_retired = httpx2.Client(transport=primary)
                        self.addCleanup(fresh_with_retired.close)
                        with self.assertRaisesRegex(RuntimeError, "transport retired"):
                            sdk.set_httpx_client(fresh_with_retired)
                        self.assertIn(original, sdk._displaced_clients)
                    finally:
                        release_request.set()
                    self.assertEqual(req.result(timeout=5).status_code, 200)


class AsyncAstraLifecycleRegressions(unittest.IsolatedAsyncioTestCase):
    async def test_m1_async_normal_exit_defers_transport_exit_until_active_request_finishes(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                request_started = asyncio.Event()
                release_request = asyncio.Event()
                exits = []

                class LeaseAsyncTransport(httpx2.AsyncBaseTransport):
                    def __init__(self):
                        self.exited = False

                    async def handle_async_request(self, request):
                        request_started.set()
                        await release_request.wait()
                        if self.exited:
                            raise RuntimeError("async transport exited while request was active")
                        return httpx2.Response(200, content=b"{}")

                    async def __aenter__(self):
                        return self

                    async def __aexit__(self, exc_type, exc_val, exc_tb):
                        self.exited = True
                        exits.append((exc_type, exc_val, exc_tb))

                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                transport = LeaseAsyncTransport()
                sdk = cls(base_url="https://example.test", httpx_args={"transport": transport}, **kwargs)
                marker_err = ValueError("async context body error")

                try:
                    with self.assertRaises(ValueError):
                        async with sdk:
                            req_task = asyncio.create_task(sdk._async_request({"method": "GET", "url": "/"}))
                            await asyncio.wait_for(request_started.wait(), timeout=5)
                            raise marker_err
                    self.assertFalse(transport.exited)
                    self.assertIsNone(sdk._async_client)
                finally:
                    release_request.set()
                resp = await asyncio.wait_for(req_task, timeout=5)
                self.assertEqual(resp.status_code, 200)
                self.assertTrue(transport.exited)
                self.assertEqual(len(exits), 1)
                self.assertIs(exits[0][0], ValueError)
                self.assertIs(exits[0][1], marker_err)

    async def test_m2_cannot_reinstall_pending_failed_entry_async_client_or_retired_transport(self):
        for cls in (Client, AuthenticatedClient):
            with self.subTest(client=cls.__name__):
                mount_entering = asyncio.Event()
                request_started = asyncio.Event()
                release_request = asyncio.Event()

                class LeaseAsyncPrimary(httpx2.AsyncBaseTransport):
                    def __init__(self):
                        self.exited = False

                    async def handle_async_request(self, request):
                        request_started.set()
                        await release_request.wait()
                        return httpx2.Response(200, content=b"{}")

                    async def __aenter__(self):
                        return self

                    async def __aexit__(self, *args):
                        self.exited = True

                class FailingAsyncMount(httpx2.AsyncBaseTransport):
                    async def handle_async_request(self, request):
                        return httpx2.Response(200)

                    async def __aenter__(self):
                        mount_entering.set()
                        await request_started.wait()
                        raise ValueError("async mount boom")

                kwargs = {"token": "token"} if cls is AuthenticatedClient else {}
                primary = LeaseAsyncPrimary()
                sdk = cls(
                    base_url="https://example.test",
                    httpx_args={"transport": primary, "mounts": {"https://m.test": FailingAsyncMount()}},
                    **kwargs,
                )
                original = sdk.get_async_httpx_client()

                async def enter():
                    async with sdk:
                        pass

                enter_task = asyncio.create_task(enter())
                await asyncio.wait_for(mount_entering.wait(), timeout=5)
                req_task = asyncio.create_task(sdk._async_request({"method": "GET", "url": "/"}))
                try:
                    with self.assertRaisesRegex(ValueError, "async mount boom"):
                        await asyncio.wait_for(enter_task, timeout=5)
                    shutdown = sdk._displaced_async_clients.get(original)
                    self.assertIsNotNone(shutdown)
                    self.assertFalse(shutdown.client_close_attempted)

                    with self.assertRaisesRegex(RuntimeError, "closed or closing"):
                        sdk.set_async_httpx_client(original)
                    self.assertIs(sdk._displaced_async_clients.get(original), shutdown)

                    fresh_with_retired = httpx2.AsyncClient(transport=primary)
                    self.addAsyncCleanup(fresh_with_retired.aclose)
                    with self.assertRaisesRegex(RuntimeError, "transport retired"):
                        sdk.set_async_httpx_client(fresh_with_retired)
                finally:
                    release_request.set()
                self.assertEqual((await asyncio.wait_for(req_task, timeout=5)).status_code, 200)
                self.assertTrue(primary.exited)

    async def test_l6_async_endpoint_offloads_large_responses_only(self):
        source = {"deployment_id": "d1", "node_id": "n1", "process_boot_nonce": "b1"}
        small_payload = json.dumps(
            {
                "items": [],
                "complete": True,
                "next_cursor": "0",
                "source": source,
            }
        ).encode()
        large_payload = json.dumps(
            {
                "items": [],
                "complete": True,
                "next_cursor": "a" * (40 * 1024),
                "source": source,
            }
        ).encode()

        def make_client(payload: bytes):
            return AuthenticatedClient(
                base_url="https://example.test",
                token="admin",
                httpx_args={"transport": httpx2.MockTransport(lambda req: httpx2.Response(200, content=payload))},
            )

        with patch("busbar_admin.types.asyncio.to_thread", wraps=asyncio.to_thread) as to_thread:
            async with make_client(small_payload) as client:
                small_res = await get_records.asyncio_detailed(client=client)
            self.assertEqual(small_res.status_code, 200)
            to_thread.assert_not_called()

            async with make_client(large_payload) as client:
                large_res = await get_records.asyncio_detailed(client=client)
            self.assertEqual(large_res.status_code, 200)
            to_thread.assert_called_once()

    async def test_async_request_offloads_large_json_payloads_only(self):
        small_req = InstallPluginReq(file="small.tar.gz", tarball_b64="AA==")
        large_req = InstallPluginReq(file="large.tar.gz", tarball_b64="A" * (40 * 1024))

        def make_client():
            return AuthenticatedClient(
                base_url="https://example.test",
                token="admin",
                httpx_args={"transport": httpx2.MockTransport(lambda req: httpx2.Response(204))},
            )

        with patch("busbar_admin.client.asyncio.to_thread", wraps=asyncio.to_thread) as to_thread:
            async with make_client() as client:
                small_res = await post_plugins.asyncio_detailed(client=client, body=small_req)
            self.assertEqual(small_res.status_code, 204)
            to_thread.assert_not_called()

            async with make_client() as client:
                large_res = await post_plugins.asyncio_detailed(client=client, body=large_req)
            self.assertEqual(large_res.status_code, 204)
            to_thread.assert_called_once()


class EndpointAndModelContractRegressions(unittest.TestCase):
    def test_issue3_key_usage_doc_reflects_all_time_attribution(self):
        doc = " ".join(get_keys_id_usage.sync.__doc__.lower().split())
        self.assertIn("all-time", doc)
        self.assertNotIn("current-window", doc)
        self.assertNotIn("budget-window", doc)

    def test_m3_to_standard_json_rejects_nonfinite_and_overflow(self):
        for bad in (Decimal("NaN"), Decimal("Infinity"), Decimal("1e400"), float("nan"), float("inf")):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                to_standard_json({"x": bad})

    def test_audit_range_cursor_max_length(self):
        cursor = "é" * 256
        params = get_audit_range._get_kwargs(from_=0, to=1, cursor=cursor)["params"]
        self.assertEqual(params["cursor"], cursor)
        with self.assertRaisesRegex(ValueError, "cursor.*256"):
            get_audit_range._get_kwargs(from_=0, to=1, cursor=cursor + "x")

    def test_l1_get_records_attributes_query_mapping(self):
        kwargs = get_records._get_kwargs(unit="tokens", attributes={"model": "gpt-4", "region": "us-east"})
        self.assertEqual(
            kwargs["params"],
            {"unit": "tokens", "attr.model": "gpt-4", "attr.region": "us-east"},
        )
        with self.assertRaises(TypeError):
            get_records._get_kwargs(attributes="not-a-mapping")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            get_records._get_kwargs(attributes={"model": 123})  # type: ignore[dict-item]
        with self.assertRaises(ValueError):
            get_records._get_kwargs(attributes={"": "gpt-4"})

    def test_l2_groups_and_hooks_support_include_projection_param(self):
        self.assertEqual(get_groups._get_kwargs(include="usage")["params"], {"limit": 200, "include": "usage"})
        self.assertEqual(get_hooks._get_kwargs(include="health,status")["params"], {"limit": 200, "include": "health,status"})

    def test_l3_views_repeatable_filter_accepts_str_and_sequence(self):
        single = get_kinds_kind_instances_id_views_view._get_kwargs("plane", "inst", "v", filter_="a:1")
        self.assertEqual(single["params"], {"filter": "a:1"})
        req_single = httpx2.Request("GET", "https://example.test" + single["url"], params=single["params"])
        self.assertEqual(req_single.url.params.get_list("filter"), ["a:1"])

        multi = get_kinds_kind_instances_id_views_view._get_kwargs("plane", "inst", "v", filter_=("a:1", "b:2"))
        self.assertEqual(multi["params"], {"filter": ["a:1", "b:2"]})
        req_multi = httpx2.Request("GET", "https://example.test" + multi["url"], params=multi["params"])
        self.assertEqual(req_multi.url.params.get_list("filter"), ["a:1", "b:2"])

        with self.assertRaises(TypeError):
            get_kinds_kind_instances_id_views_view._get_kwargs("plane", "inst", "v", filter_=b"a:1")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            get_kinds_kind_instances_id_views_view._get_kwargs("plane", "inst", "v", filter_=[1])  # type: ignore[list-item]

    def test_l4_constrained_integer_bounds_checked_on_construction_decode_and_serialize(self):
        # Construction
        with self.assertRaises(ValueError):
            ConfigInputHook(kind="gate", module="m", priority=65536)
        with self.assertRaises(ValueError):
            ConfigInputHook(kind="gate", module="m", priority=-1)
        with self.assertRaises(ValueError):
            ConfigInputHook(kind="gate", module="m", timeout_ms=18446744073709551616)
        with self.assertRaises(ValueError):
            ConfigInputLimitType67(concurrent=-1)
        with self.assertRaises(ValueError):
            ConfigInputLimitType67(concurrent=18446744073709551616)

        # Decoding
        with self.assertRaises(ValueError):
            ConfigInputHook.from_dict({"kind": "gate", "module": "m", "priority": 65536})
        with self.assertRaises(ValueError):
            ConfigInputHook.from_dict({"kind": "gate", "module": "m", "output_window_bytes": -1})
        with self.assertRaises(ValueError):
            ConfigInputLimitType67.from_dict({"concurrent": -1})

        # Boundary acceptance
        ok_hook = ConfigInputHook.from_dict(
            {"kind": "gate", "module": "m", "priority": 65535, "timeout_ms": 18446744073709551615}
        )
        self.assertEqual(ok_hook.priority, 65535)
        self.assertEqual(ok_hook.timeout_ms, 18446744073709551615)

        ok_limit = ConfigInputLimitType67.from_dict({"concurrent": 18446744073709551615})
        self.assertEqual(ok_limit.concurrent, 18446744073709551615)

        # Serialization after post-construction mutation
        ok_hook.priority = 65536
        with self.assertRaises(ValueError):
            ok_hook.to_dict()
        ok_limit.concurrent = -1
        with self.assertRaises(ValueError):
            ok_limit.to_dict()

        # Nullable uint16 status on UnitRecord
        rec_payload = {
            "arrived_at_ms": 0,
            "arrived_at_precision": "ms",
            "attempts": [],
            "attempts_total": 0,
            "attributes": {},
            "category": "plane",
            "delegate": None,
            "delivery": {"body_bytes": 0, "reason": None, "state": "delivered"},
            "finish": "stop",
            "group": None,
            "hash": "0" * 64,
            "instance": "i1",
            "key": None,
            "kind": "llm",
            "labels": {},
            "minted_via": None,
            "op_class": "chat",
            "outcome": "ok",
            "priced": True,
            "priced_by": "rate",
            "provider": None,
            "rate_card_version": "1",
            "reason": None,
            "schema": "1",
            "seq": "1",
            "spend_micros": "0",
            "status": 65535,
            "target": None,
            "timing": {"ttft_us": 1, "queue_us": 1, "total_us": 1},
            "unit": "requests",
            "unit_key": "u1",
            "usage": {"classes": {}, "fee_count": 0},
            "user": None,
        }
        self.assertEqual(UnitRecord.from_dict(rec_payload).status, 65535)
        self.assertIsNone(UnitRecord.from_dict({**rec_payload, "status": None}).status)
        with self.assertRaisesRegex(ValueError, "status must be <= 65535"):
            UnitRecord.from_dict({**rec_payload, "status": 65536})

    def test_constrained_integer_fields_reject_booleans_on_construction_and_serialization(self):
        for bad in (True, False, "1"):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(TypeError, "Expected an integer for requests"):
                    ConfigInputLimitType0(per=ConfigInputLimitType0Per.MINUTE, requests=bad)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "Expected an integer for concurrent"):
                    ConfigInputLimitType67(concurrent=bad)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "Expected an integer for priority"):
                    ConfigInputHook(kind=ConfigInputHookKind.GATE, module="m", priority=bad)  # type: ignore[arg-type]
                with self.assertRaisesRegex(TypeError, "Expected an integer for output_window_bytes"):
                    ConfigInputHook(kind=ConfigInputHookKind.GATE, module="m", output_window_bytes=bad)  # type: ignore[arg-type]

        valid_limit = ConfigInputLimitType0(per=ConfigInputLimitType0Per.MINUTE, requests=1)
        valid_limit.requests = True  # type: ignore[assignment]
        with self.assertRaisesRegex(TypeError, "Expected an integer for requests"):
            valid_limit.to_dict()

        valid_hook = ConfigInputHook(kind=ConfigInputHookKind.GATE, module="m", output_window_bytes=None)
        self.assertIsNone(valid_hook.to_dict()["output_window_bytes"])
        valid_hook.output_window_bytes = False  # type: ignore[assignment]
        with self.assertRaisesRegex(TypeError, "Expected an integer for output_window_bytes"):
            valid_hook.to_dict()

    def test_config_input_group_limits_serialization_avoids_redundant_isinstance_chain(self):
        source = (ROOT / "busbar_admin/models/config_input_group.py").read_text()
        self.assertNotIn("isinstance(limits_item_data, ConfigInputLimitType", source)
        group = ConfigInputGroup.from_dict({"limits": [{"concurrent": 2}]})
        self.assertEqual(group.to_dict(), {"limits": [{"concurrent": 2}]})

    def test_grant_lists_not_double_validated_in_key_views(self):
        for name in ("key_view.py", "created_key_view.py", "rotated_key_view.py"):
            source = (ROOT / "busbar_admin/models" / name).read_text()
            self.assertNotIn("Key grants must be lists of strings or None", source)

    def test_l5_endpoint_docstring_matches_actual_parsing_behavior(self):
        doc = " ".join(get_info.sync.__doc__.split())
        self.assertIn("2xx/3xx response body cannot be parsed", doc)
        self.assertIn("Undocumented status codes with parseable default error bodies return the parsed error model", doc)

    def test_l7_concurrent_limit_dispatches_without_67_failed_attempts(self):
        with (
            patch.object(ConfigInputLimitType0, "from_dict", wraps=ConfigInputLimitType0.from_dict) as spy0,
            patch.object(ConfigInputLimitType67, "from_dict", wraps=ConfigInputLimitType67.from_dict) as spy67,
        ):
            group = ConfigInputGroup.from_dict({"limits": [{"concurrent": 2}]})
            child = ConfigInputChildDefault.from_dict({"limits": [{"concurrent": 3}]})
            patch_body = PatchGroupsNameBody.from_dict({"limits": [{"concurrent": 4}]})
        spy0.assert_not_called()
        self.assertEqual(spy67.call_count, 3)
        self.assertEqual(group.limits[0].concurrent, 2)
        self.assertEqual(child.limits[0].concurrent, 3)
        self.assertEqual(patch_body.limits[0].concurrent, 4)

    def test_l8_importing_single_endpoint_keeps_models_lazy(self):
        code = (
            "import sys; "
            "from busbar_admin.api.default import get_info; "
            "import busbar_admin.models as m; "
            "loaded = [k for k in sys.modules if k.startswith('busbar_admin.models.')]; "
            "assert 'busbar_admin.models.whoami_view' not in sys.modules, loaded; "
            "assert 'busbar_admin.models.config_input_limit_type_67' not in sys.modules, loaded; "
            "assert 'WhoamiView' in m.__all__; "
            "wv = m.WhoamiView; "
            "assert wv.__name__ == 'WhoamiView'; "
            "assert 'busbar_admin.models.whoami_view' in sys.modules; "
            "print(len(loaded))"
        )
        proc = subprocess.run(
            [sys.executable, "-c", code],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        loaded_count = int(proc.stdout.strip())
        self.assertLess(loaded_count, 20)


class AstraRoundTwoRegressions(unittest.TestCase):
    def test_m1_hook_attach_position_allows_word_and_checks_int_bounds(self):
        word_req = HookAttachRequest(position=HookPositionWord.LAST)
        self.assertEqual(word_req.to_dict(), {"position": "last"})
        parsed_word = HookAttachRequest.from_dict({"position": "last"})
        self.assertEqual(parsed_word.position, HookPositionWord.LAST)

        num_req = HookAttachRequest(position=0)
        self.assertEqual(num_req.to_dict(), {"position": 0})
        self.assertEqual(HookAttachRequest.from_dict({"position": 4294967295}).position, 4294967295)

        for bad in (-1, 4294967296):
            with self.assertRaises(ValueError):
                HookAttachRequest(position=bad)
            with self.assertRaises(ValueError):
                HookAttachRequest.from_dict({"position": bad})
        with self.assertRaises(TypeError):
            HookAttachRequest(position=True)  # type: ignore[arg-type]

    def test_m4_hook_settings_one_of_and_disjoint_set_remove(self):
        s0 = PatchHooksNameSettingsBodyType0Settings()
        e0 = PatchHooksNameSettingsBodyType0Edit(remove=["x"])
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType0(settings=s0, edit=e0)
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType0.from_dict({"settings": {}, "edit": {"remove": ["x"]}})

        e1 = PatchHooksNameSettingsBodyType1Edit(remove=["x"])
        s1 = PatchHooksNameSettingsBodyType1Settings()
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType1(edit=e1, settings=s1)
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType1.from_dict({"edit": {"remove": ["x"]}, "settings": {}})

        combined = PatchHooksNameSettingsBodyType0(settings=s0)
        with self.assertRaises(ValueError):
            combined["edit"] = {}
        combined.additional_properties["edit"] = {}
        with self.assertRaises(ValueError):
            patch_hooks_name_settings._get_kwargs("hook", body=combined)

        overlap_set0 = PatchHooksNameSettingsBodyType0EditSet.from_dict({"token": "a"})
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType0Edit(set_=overlap_set0, remove=["token"])
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType0Edit.from_dict({"set": {"token": "a"}, "remove": ["token"]})

        overlap_set1 = PatchHooksNameSettingsBodyType1EditSet.from_dict({"k": 1})
        with self.assertRaises(ValueError):
            PatchHooksNameSettingsBodyType1Edit(set_=overlap_set1, remove=["k"])
        with self.assertRaises(ValueError):
            SettingsModificationEdit(set_=SettingsModificationEditSet.from_dict({"k": 1}), remove=["k"])
        with self.assertRaises(ValueError):
            PutConfigSettingsConfigDocumentModificationDocumentPatch(
                set_=PutConfigSettingsConfigDocumentModificationDocumentPatchSet.from_dict({"/limits/x": 1}),
                remove=["/limits"],
            )

    def test_settings_edits_treat_slash_prefixed_keys_as_literal(self):
        payload = {"set": {"/a/b": 1}, "remove": ["/a"]}
        for model in (PatchHooksNameSettingsBodyType1Edit, PutConfigSettingsBodyType2InstanceEditEdit):
            with self.subTest(model=model.__name__):
                self.assertEqual(model.from_dict(payload).to_dict(), payload)
                with self.assertRaises(ValueError):
                    model.from_dict({"set": {"/a": 1}, "remove": ["/a"]})

    def test_l1_uint64_format_bounds_derived(self):
        max_u64 = 18446744073709551615
        ok = AmendRateHistoryReq(effective_from=0, effective_until=max_u64, reason="fix", per_request_fee=max_u64)
        self.assertEqual(ok.to_dict()["effective_until"], max_u64)
        with self.assertRaisesRegex(ValueError, "18446744073709551615"):
            AmendRateHistoryReq(effective_from=0, effective_until=max_u64 + 1, reason="fix")
        with self.assertRaisesRegex(ValueError, "18446744073709551615"):
            AmendRateHistoryReq.from_dict({"effective_from": 0, "effective_until": max_u64 + 1, "reason": "fix"})

    def test_l2_query_parameter_type_and_range_validation(self):
        with self.assertRaises(TypeError):
            get_records._get_kwargs(limit="bad")  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            get_records._get_kwargs(limit=True)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            get_records._get_kwargs(limit=-1)
        with self.assertRaises(ValueError):
            get_records._get_kwargs(limit=1001)
        with self.assertRaises(ValueError):
            get_records._get_kwargs(wait=31)
        with self.assertRaises(ValueError):
            get_audit_range._get_kwargs(from_=-1, to=0)
        with self.assertRaises(TypeError):
            get_keys._get_kwargs(cursor=123)  # type: ignore[arg-type]
        self.assertEqual(get_records._get_kwargs(limit=10, wait=30)["params"], {"limit": 10, "wait": 30})

    def test_l3_array_min_max_and_unique_items(self):
        with self.assertRaises(ValueError):
            ConfigInputPlaneRoute(auth_instances=[])
        with self.assertRaises(ValueError):
            ConfigInputPlaneRoute(auth_instances=["a", "a"])
        with self.assertRaises(ValueError):
            ConfigInputPlaneRoute.from_dict({"auth_instances": []})
        with self.assertRaises(ValueError):
            ConfigInputPlaneRoute.from_dict({"auth_instances": ["a", "a"]})
        ok = ConfigInputPlaneRoute.from_dict({"auth_instances": ["a", "b"]})
        self.assertEqual(ok.to_dict()["auth_instances"], ["a", "b"])

        import bench.hot_paths as hot_paths

        describe_dict = hot_paths.sample(hot_paths.COMPONENTS["Describe"], 2, [0])
        self.assertEqual(len(describe_dict["actions"]), 1)
        dup_action = dict(describe_dict["actions"][0])
        with self.assertRaises(ValueError):
            Describe.from_dict({**describe_dict, "actions": [describe_dict["actions"][0], dup_action]})

    def test_l4_catalog_error_code_pattern_and_unknown_valid_code(self):
        unknown_valid = {
            "code": "BUSBAR-9999",
            "error": {
                "code": "future_code",
                "reason": None,
                "message": "future refusal",
                "request_id": "req-1",
                "retryable": False,
                "details": {},
            },
        }
        parsed = Error.from_dict(unknown_valid)
        self.assertEqual(parsed.code, "BUSBAR-9999")
        for bad in ("BUSBAR-123", "INVALID-0001", "conflict", ""):
            with self.assertRaises(ValueError):
                Error.from_dict({**unknown_valid, "code": bad})
            with self.assertRaises(ValueError):
                Error(code=bad, error=parsed.error)

    def test_m2_sync_get_httpx_client_rechecks_manual_closed_under_lock(self):
        for cls in (Client, AuthenticatedClient):
            kwargs = {"token": "admin"} if cls is AuthenticatedClient else {}
            sdk = cls(base_url="https://example.test", **kwargs)
            manual = httpx2.Client(base_url="https://example.test")
            sdk.set_httpx_client(manual)
            with sdk:
                pass
            # After context exit, simulate racing into construction before _manual_sync_client_closed check.
            entered = threading.Event()
            release = threading.Event()
            real_client = httpx2.Client

            def slow_client(*a, **kw):
                entered.set()
                release.wait(timeout=5)
                return real_client(*a, **kw)

            with patch("busbar_admin.client.httpx2.Client", side_effect=slow_client):
                # Temporarily clear flag so first lock passes and races with exit setting the flag.
                sdk._manual_sync_client_closed = False
                with ThreadPoolExecutor(max_workers=1) as pool:
                    fut = pool.submit(sdk.get_httpx_client)
                    self.assertTrue(entered.wait(timeout=5))
                    sdk._manual_sync_client_closed = True
                    release.set()
                    with self.assertRaisesRegex(RuntimeError, "set_httpx_client"):
                        fut.result()
                self.assertIsNone(sdk._client)

    def test_m3_sync_shared_transport_close_deferred_not_skipped(self):
        started = threading.Event()
        release = threading.Event()
        closes: list[int] = []

        class SharedTransport(httpx2.BaseTransport):
            def handle_request(self, request):
                started.set()
                release.wait(timeout=5)
                return httpx2.Response(200)

            def close(self):
                closes.append(1)

        transport = SharedTransport()
        sdk = AuthenticatedClient(base_url="https://example.test", token="admin")
        first = httpx2.Client(base_url="https://example.test", transport=transport)
        second = httpx2.Client(base_url="https://example.test", transport=transport)
        sdk.set_httpx_client(first)
        with ThreadPoolExecutor(max_workers=1) as pool:
            req_fut = pool.submit(lambda: sdk._request({"method": "GET", "url": "/"}))
            self.assertTrue(started.wait(timeout=5))
            # Displace first (retains active request on SharedTransport) via second, then exit second while first is active.
            sdk._sync_client_lock.acquire()
            try:
                sdk._displaced_clients[first] = sdk._displaced_clients.get(first) or __import__("busbar_admin.client", fromlist=["_ClientShutdown"])._ClientShutdown(first, exclude=(transport,))
                sdk._client = None
                sdk._owns_client = False
            finally:
                sdk._sync_client_lock.release()
            sdk.set_httpx_client(second)
            with sdk:
                pass
            # second exited while first still has active request -> must remain pending, NOT closed yet!
            self.assertEqual(closes, [])
            self.assertIn(second, sdk._displaced_clients)
            release.set()
            self.assertEqual(req_fut.result().status_code, 200)
        self.assertEqual(len(closes), 1)
        self.assertNotIn(second, sdk._displaced_clients)


class AstraRoundTwoAsyncRegressions(unittest.IsolatedAsyncioTestCase):
    async def test_m2_async_get_httpx_client_rechecks_manual_closed_under_lock(self):
        sdk = AuthenticatedClient(base_url="https://example.test", token="admin")
        manual = httpx2.AsyncClient(base_url="https://example.test")
        sdk.set_async_httpx_client(manual)
        async with sdk:
            pass
        sdk._manual_async_client_closed = False
        orig_async_client = httpx2.AsyncClient

        def race_factory(*a, **kw):
            sdk._manual_async_client_closed = True
            return orig_async_client(*a, **kw)

        with patch("busbar_admin.client.httpx2.AsyncClient", side_effect=race_factory):
            with self.assertRaisesRegex(RuntimeError, "set_async_httpx_client"):
                sdk.get_async_httpx_client()
        await sdk.aclose_displaced_clients()
        self.assertIsNone(sdk._async_client)

    async def test_m3_async_shared_transport_close_deferred_not_skipped(self):
        started = asyncio.Event()
        release = asyncio.Event()
        closes: list[int] = []

        class SharedAsyncTransport(httpx2.AsyncBaseTransport):
            async def handle_async_request(self, request):
                started.set()
                await release.wait()
                return httpx2.Response(200)

            async def aclose(self):
                closes.append(1)

        transport = SharedAsyncTransport()
        sdk = AuthenticatedClient(base_url="https://example.test", token="admin")
        first = httpx2.AsyncClient(base_url="https://example.test", transport=transport)
        second = httpx2.AsyncClient(base_url="https://example.test", transport=transport)
        sdk.set_async_httpx_client(first)
        req_task = asyncio.create_task(sdk._async_request({"method": "GET", "url": "/"}))
        await asyncio.wait_for(started.wait(), timeout=5)
        from busbar_admin.client import _ClientShutdown

        with sdk._async_client_lock:
            sdk._displaced_async_clients[first] = _ClientShutdown(first, exclude=(transport,))
            sdk._async_client = None
            sdk._owns_async_client = False
        sdk.set_async_httpx_client(second)
        async with sdk:
            pass
        self.assertEqual(closes, [])
        self.assertIn(second, sdk._displaced_async_clients)
        release.set()
        self.assertEqual((await asyncio.wait_for(req_task, timeout=5)).status_code, 200)
        self.assertEqual(len(closes), 1)
        self.assertNotIn(second, sdk._displaced_async_clients)

    async def test_l5_async_endpoint_offloads_to_dict_for_large_bodies_only(self):
        main_tid = threading.get_ident()
        call_tids: list[int] = []
        orig_to_dict = InstallPluginReq.to_dict

        def tracked_to_dict(self_req):
            call_tids.append(threading.get_ident())
            return orig_to_dict(self_req)

        small_req = InstallPluginReq(file="small.tar.gz", tarball_b64="AA==")
        large_req = InstallPluginReq(file="large.tar.gz", tarball_b64="A" * (40 * 1024))

        with patch.object(InstallPluginReq, "to_dict", tracked_to_dict):
            async with AuthenticatedClient(
                base_url="https://example.test",
                token="admin",
                httpx_args={"transport": httpx2.MockTransport(lambda req: httpx2.Response(204))},
            ) as client:
                await post_plugins.asyncio_detailed(client=client, body=small_req)
                await post_plugins.asyncio_detailed(client=client, body=large_req)

        self.assertEqual(len(call_tids), 2)
        self.assertEqual(call_tids[0], main_tid)
        self.assertNotEqual(call_tids[1], main_tid)

    def test_l6_bench_hot_paths_generates_valid_bounded_fixtures(self):
        import bench.hot_paths as hot_paths

        with hot_paths.cases() as benchmarks:
            self.assertIn("key_by_id", benchmarks)
            self.assertIn("audit_200", benchmarks)
            self.assertIn("error_400", benchmarks)
            for name in ("info", "key_by_id", "keys_200", "usage_200", "audit_200", "error_400"):
                fn, _ = benchmarks[name]
                rsp = fn()
                self.assertIn(rsp.status_code, (200, 400))
