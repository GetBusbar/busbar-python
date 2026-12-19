import asyncio
import importlib
import json
import unittest
from pathlib import Path

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import (
    delete_plugins_file,
    get_config_tree,
    get_kinds_kind_instances_id_views_view,
    get_plugins,
    get_plugins_file_schema,
    get_usage,
    post_api_v1_admin_keys,
    post_keys,
    put_admin_auth,
)
from busbar_admin.models import CreateKeyReq, Error, HookStatusView, HookView, KeyView, PutAuthBody

from tests.wire_fixtures import error_body, hook_metadata, key_metadata


def hook_status():
    return {
        "name": "hook",
        "desired": {"settings_keys": ["token"], "settings_version": 1},
        "reported": None,
        "drift": None,
        "drift_keys": [],
        "metrics": [],
        "as_of": 1,
        "source": "live",
    }


class SchemaContract(unittest.TestCase):
    def test_query_string_patterns(self):
        for endpoint, args, name, valid, invalid in (
            (get_usage, (), "as_of", "aB09" * 10, ("1", "g" * 40, "a" * 40 + "\n")),
            (get_config_tree, (), "section", "limits.request_body_max_bytes", (".a", "a..b", "a.")),
            (delete_plugins_file, ("plugin",), "expected_archive_sha256", "af" * 32, ("a" * 63, "A" * 64)),
            (get_plugins_file_schema, ("plugin",), "expected_archive_sha256", "af" * 32, ("a" * 63, "A" * 64)),
        ):
            with self.subTest(endpoint=endpoint.__name__):
                self.assertEqual(endpoint._get_kwargs(*args, **{name: valid})["params"], {name: valid})
                self.assertNotIn(name, endpoint._get_kwargs(*args)["params"])
            for value in invalid:
                with self.subTest(endpoint=endpoint.__name__, value=value), self.assertRaises(ValueError):
                    endpoint._get_kwargs(*args, **{name: value})

        build = get_kinds_kind_instances_id_views_view._get_kwargs
        filters = ("field:", "other:a:b")
        self.assertEqual(build("plane", "inst", "v", filter_=filters)["params"], {"filter": list(filters)})
        for value in ("missing", ":value", ("field:ok", "missing")):
            with self.subTest(filter_=value), self.assertRaises(ValueError):
                build("plane", "inst", "v", filter_=value)

    def test_settings_union_branches_keep_typed_members_and_exact_values(self):
        for prefix, classes in [
            ("settings", ("SettingsReplacement", "SettingsModification")),
            (
                "patch_hooks_name_settings_body_type",
                ("PatchHooksNameSettingsBodyType0", "PatchHooksNameSettingsBodyType1"),
            ),
        ]:
            for index, class_name in enumerate(classes):
                with self.subTest(model=class_name):
                    suffix = ("replacement", "modification")[index] if prefix == "settings" else str(index)
                    module = importlib.import_module(f"busbar_admin.models.{prefix}_{suffix}")
                    model = getattr(module, class_name)
                    values = {"counter": 18446744073709551615, "optional": None}
                    payload = {"settings": values} if index == 0 else {"edit": {"set": values, "remove": ["retired"]}}
                    body = model.from_dict(payload)
                    member = body.settings if index == 0 else body.edit.set_
                    self.assertEqual(member.to_dict(), values)
                    self.assertEqual(body.to_dict(), payload)

    def test_key_creation_transmits_body_and_parses_current_signed_token(self):
        seen = []
        payload = {**key_metadata(), "token": "once-secret", "expires_at": 99, "group_provisioned": False}

        def handle(request):
            seen.append(request)
            self.assertEqual(request.headers["authorization"], "Bearer admin")
            return httpx2.Response(201, json=payload)

        with AuthenticatedClient(
            base_url="https://example.test", token="admin", httpx_args={"transport": httpx2.MockTransport(handle)}
        ) as client:
            result = post_api_v1_admin_keys.sync(client=client, body=CreateKeyReq(name="test", group=None))
        self.assertIs(post_api_v1_admin_keys.sync, post_keys.sync)
        body = json.loads(seen[0].content)
        self.assertEqual(body["name"], "test")
        self.assertIsNone(body["group"])
        self.assertEqual(seen[0].headers["content-type"], "application/json")
        self.assertEqual(result.token, "once-secret")
        self.assertIsNone(result.group)
        self.assertNotIn("once-secret", repr(result))
        self.assertEqual(KeyView.from_dict(key_metadata()).state, "active")

    def test_async_admin_auth_body_preserves_explicit_empty_chain(self):
        seen = []

        def handle(request):
            seen.append(json.loads(request.content))
            self.assertEqual(request.headers["authorization"], "Bearer admin")
            return httpx2.Response(
                200, json={"configured": False, "modules": [], "applied": True, "config_version": 2, "note": "open"}
            )

        async def run():
            async with AuthenticatedClient(
                base_url="https://example.test", token="admin", httpx_args={"transport": httpx2.MockTransport(handle)}
            ) as client:
                return await put_admin_auth.asyncio(client=client, body=PutAuthBody(admin_auth=[]))

        result = asyncio.run(run())
        self.assertEqual(seen, [{"admin_auth": []}])
        self.assertFalse(result.configured)
        self.assertEqual(result.modules, [])

    def test_hook_projections_parse_key_names_and_drift(self):
        status = HookStatusView.from_dict(hook_status())
        self.assertEqual(status.desired.settings_keys, ["token"])
        self.assertIsNone(status.reported)
        self.assertEqual(status.drift_keys, [])
        hook = HookView.from_dict(hook_metadata())
        self.assertEqual(hook.settings_keys, ["token"])
        self.assertEqual(hook.fires_at, ["request"])
        self.assertIsNone(hook.to_dict()["on_empty"])
        self.assertEqual(hook.to_dict()["signals"], ["requested_model", "latency"])
        self.assertIs(hook.to_dict()["default"], True)
        self.assertNotIn("at", hook.to_dict())

    def test_documented_error_envelopes_are_preserved(self):
        for status in (400, 500):
            with self.subTest(status=status):
                payload = error_body("invalid_request" if status == 400 else "internal", "failure")
                with AuthenticatedClient(
                    base_url="https://example.test",
                    token="admin",
                    httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(status, json=payload))},
                ) as client:
                    result = get_plugins.sync(client=client, type_="invalid")
                self.assertIsInstance(result, Error)
                self.assertEqual(result.error.code, payload["error"]["code"])

    def test_nullable_models_reject_malformed_present_objects(self):
        payload = hook_status()
        payload["reported"] = {"settings_keys": []}
        with self.assertRaises(ValueError):
            HookStatusView.from_dict(payload)

    def test_removed_key_limits_are_not_silently_discarded(self):
        with self.assertRaises(ValueError):
            CreateKeyReq.from_dict({"name": "limited", "rpm_limit": 1})

    def test_established_endpoint_modules_remain_importable(self):
        directory = Path(__file__).parents[1] / "busbar_admin/api/default"
        aliases = list(directory.glob("*_api_v1_admin_*.py"))
        expected = {
            "delete_api_v1_admin_hooks_name": "delete_hooks_name",
            "delete_api_v1_admin_keys_id": "delete_keys_id",
            "get_api_v1_admin_admin_auth": "get_admin_auth",
            "get_api_v1_admin_audit": "get_audit",
            "get_api_v1_admin_auth": "get_auth",
            "get_api_v1_admin_config": "get_config",
            "get_api_v1_admin_config_diff": "get_config_diff",
            "get_api_v1_admin_config_versions": "get_config_versions",
            "get_api_v1_admin_config_versions_v": "get_config_versions_v",
            "get_api_v1_admin_hooks": "get_hooks",
            "get_api_v1_admin_hooks_name": "get_hooks_name",
            "get_api_v1_admin_hooks_name_health": "get_hooks_name_health",
            "get_api_v1_admin_hooks_name_schema": "get_hooks_name_schema",
            "get_api_v1_admin_hooks_name_status": "get_hooks_name_status",
            "get_api_v1_admin_info": "get_info",
            "get_api_v1_admin_keys": "get_keys",
            "get_api_v1_admin_keys_id": "get_keys_id",
            "get_api_v1_admin_keys_id_usage": "get_keys_id_usage",
            "get_api_v1_admin_openapi_json": "get_openapi_json",
            "get_api_v1_admin_plugins": "get_plugins",
            "get_api_v1_admin_usage": "get_usage",
            "patch_api_v1_admin_hooks_name_settings": "patch_hooks_name_settings",
            "patch_api_v1_admin_keys_id": "patch_keys_id",
            "post_api_v1_admin_auth_cache_flush": "post_auth_cache_flush",
            "post_api_v1_admin_config_apply": "post_config_apply",
            "post_api_v1_admin_config_reload": "post_config_reload",
            "post_api_v1_admin_config_rollback": "post_config_rollback",
            "post_api_v1_admin_config_validate": "post_config_validate",
            "post_api_v1_admin_hooks": "post_hooks",
            "post_api_v1_admin_keys": "post_keys",
            "post_api_v1_admin_keys_id_rotate": "post_keys_id_rotate",
            "put_api_v1_admin_admin_auth": "put_admin_auth",
            "put_api_v1_admin_hooks_name": "put_hooks_name",
        }
        self.assertEqual({path.stem for path in aliases}, set(expected))
        for alias, target in expected.items():
            with self.subTest(alias=alias, target=target):
                module = importlib.import_module("busbar_admin.api.default." + alias)
                canonical = importlib.import_module("busbar_admin.api.default." + target)
                for name in ("sync", "sync_detailed", "asyncio", "asyncio_detailed"):
                    self.assertIs(getattr(module, name), getattr(canonical, name))
