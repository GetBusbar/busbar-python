import unittest
from decimal import Decimal

from busbar_admin.models import (
    AuditChainRecordView,
    BuildInfo,
    ConfigInputHook,
    ConfigInputHookDefinitionOnErrorType0Type1,
    ConfigInputLimitType66,
    ConfigInputLimitType66OnExhaust,
    ConfigInputLimitType66Per,
    ConfigInputPlaneRoute,
    ConfigInputPlaneRoutes,
    CreatedKeyView,
    CreateKeyReq,
    CreateKeyReqLabels,
    ErrorError,
    InfoView,
    KeyView,
    KindsPageItemsItem,
    LedgerResidual,
    LedgerTotalsCell,
    LedgerTotalsRow,
    MemberApproveReq,
    MetricSample,
    PluginRollbackReq,
    PutConfigSettingsBodyType2InstanceEditEditSet,
    RotatedKeyView,
    TrustKeyReq,
    UnitCountView,
    UpdateKeyReq,
    UsageView,
)
from busbar_admin.types import UNSET, _decode_json, _has_unique_items
from tests.test_wire_compatibility import INFO, USAGE
from tests.wire_fixtures import key_metadata


class PropertyParsing(unittest.TestCase):
    def test_rollback_digest_in_additional_properties_is_validated_on_output(self):
        req = PluginRollbackReq(file="plugin.tar")
        key = "expected_archive_sha256"
        req[key] = "invalid"
        with self.assertRaisesRegex(ValueError, key):
            req.to_dict()
        req.additional_properties[key] = None
        with self.assertRaisesRegex(TypeError, key):
            req.to_standard_json()
        req[key] = "ab" * 32
        self.assertEqual(req.to_dict()[key], "ab" * 32)
        req.expected_archive_sha256 = "cd" * 32
        self.assertEqual(req.to_dict()[key], "cd" * 32)

    def test_budget_exhaustion_constant_checked_on_input_and_output(self):
        for invalid in ("continue", None, 1):
            with self.subTest(value=invalid, phase="construct"), self.assertRaisesRegex(ValueError, "on_exhaustion"):
                ConfigInputLimitType66(budget=10, per=ConfigInputLimitType66Per.DAY, on_exhaustion=invalid)
            limit = ConfigInputLimitType66(budget=10, per=ConfigInputLimitType66Per.DAY, on_exhaustion="finish")
            self.assertEqual(limit.to_dict()["on_exhaustion"], "finish")
            limit.on_exhaustion = invalid
            with self.subTest(value=invalid, phase="serialize"), self.assertRaisesRegex(ValueError, "on_exhaustion"):
                limit.to_dict()

    def test_unique_items_compare_json_numbers_without_rounding_or_coercing_booleans(self):
        for left, right in ((1, Decimal("1")), (1, 1.0), (0.1, Decimal("0.10")), (0, Decimal("-0"))):
            with self.subTest(left=left, right=right):
                self.assertFalse(_has_unique_items([left, right]))
                self.assertFalse(_has_unique_items([{"values": [left]}, {"values": [right]}]))
        self.assertTrue(_has_unique_items([True, 1, "1", False, Decimal("0")]))
        self.assertTrue(_has_unique_items([2**53, Decimal("9007199254740993")]))

    def test_budget_downgrade_dependencies(self):
        base = {"budget": 10, "per": "day"}
        for fields in (
            {"on_exhaust": "downgrade"},
            {"on_exhaust": "downgrade", "pool": "main"},
            {"on_exhaust": "downgrade", "downgrade_to": "backup"},
            {"downgrade_to": "backup"},
            {"on_exhaust": "block", "pool": "main", "downgrade_to": "backup"},
        ):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                ConfigInputLimitType66.from_dict({**base, **fields})

        with self.assertRaises(ValueError):
            ConfigInputLimitType66(
                budget=10, per=ConfigInputLimitType66Per.DAY, on_exhaust=ConfigInputLimitType66OnExhaust.DOWNGRADE
            )

        downgrade = {**base, "on_exhaust": "downgrade", "pool": "main", "downgrade_to": "backup"}
        for payload in (base, {**base, "on_exhaust": "block", "pool": "main"}, downgrade):
            with self.subTest(payload=payload):
                self.assertEqual(ConfigInputLimitType66.from_dict(payload).to_dict(), payload)

        limit = ConfigInputLimitType66.from_dict(downgrade)
        limit.pool = UNSET
        with self.assertRaises(ValueError):
            limit.to_dict()

    def test_lists_reject_non_array_values(self):
        for model, payload, field in (
            (InfoView, INFO, "warnings"),
            (BuildInfo, INFO["build"], "auth_modules"),
            (UsageView, USAGE, "observations"),
        ):
            for invalid in ({}, "abc", 42, None):
                with self.subTest(field=field, value=invalid), self.assertRaises((TypeError, ValueError)):
                    model.from_dict({**payload, field: invalid})

        self.assertIs(UsageView.from_dict(USAGE).observations, UNSET)
        self.assertEqual(InfoView.from_dict(INFO).warnings, [])

    def test_nullable_lists_preserve_null_and_omission(self):
        payload = {"name": "key"}
        self.assertIs(CreateKeyReq.from_dict(payload).allow_caller_credential, UNSET)
        parsed = CreateKeyReq.from_dict({**payload, "allow_caller_credential": None})
        self.assertIsNone(parsed.allow_caller_credential)
        self.assertIsNone(parsed.to_dict()["allow_caller_credential"])

    def test_nullable_integer_rejects_boolean(self):
        with self.assertRaises(TypeError):
            InfoView.from_dict({**INFO, "started_at_ms": True})

    def test_key_view_validates_caller_credential_list_elements(self):
        payload = key_metadata()
        field = "allow_caller_credential"
        self.assertIs(KeyView.from_dict(payload).allow_caller_credential, UNSET)
        self.assertNotIn(field, KeyView.from_dict(payload).to_dict())
        for value in (["credential"], [], None):
            with self.subTest(value=value):
                parsed = KeyView.from_dict({**payload, field: value})
                self.assertEqual(parsed.allow_caller_credential, value)
                self.assertEqual(parsed.to_dict()[field], value)
        with self.assertRaises(TypeError):
            KeyView.from_dict({**payload, field: [1]})

    def test_required_scalar_fields_reject_wrong_types(self):
        payload = key_metadata()
        for field, value in (("created_at", True), ("created_at", "1"), ("name", 1), ("name", None)):
            with self.subTest(field=field, value=value), self.assertRaises(TypeError):
                KeyView.from_dict({**payload, field: value})

    def test_request_identifier_patterns(self):
        digest = "0a" * 32
        malformed = ("x", "a" * 63, "a" * 65, "A" * 64, "g" * 64, digest + "\n")
        blank = ("", " \t\n")
        cases = (
            (MemberApproveReq, {}, "fingerprint", digest, malformed),
            (PluginRollbackReq, {"file": "plugin.tar"}, "expected_archive_sha256", digest, malformed),
            (TrustKeyReq, {"key": "a/b"}, "expected_digest", " seen ", blank),
            (ConfigInputHookDefinitionOnErrorType0Type1, {}, "hook", " fallback ", blank),
        )
        for model, base, field, valid, invalid_values in cases:
            payload = {**base, field: valid}
            self.assertEqual(model.from_dict(payload).to_dict(), payload)
            for value in invalid_values:
                with self.subTest(field=field, value=value):
                    invalid = {**base, field: value}
                    with self.assertRaisesRegex(ValueError, field):
                        model.from_dict(invalid)
                    with self.assertRaisesRegex(ValueError, field):
                        model(**invalid)
                    request = model(**payload)
                    setattr(request, field, value)
                    with self.assertRaisesRegex(ValueError, field):
                        request.to_dict()

        self.assertEqual(PluginRollbackReq.from_dict({"file": "plugin.tar"}).to_dict(), {"file": "plugin.tar"})
        with self.assertRaises(TypeError):
            PluginRollbackReq.from_dict({"file": "plugin.tar", "expected_archive_sha256": None})
        trust = {"key": "a/b", "expected_digest": None}
        self.assertEqual(TrustKeyReq.from_dict(trust).to_dict(), trust)
        with self.assertRaises(KeyError):
            TrustKeyReq.from_dict({"key": "a/b"})

    def test_optional_non_nullable_scalars_reject_wrong_types(self):
        kind = {
            "category": "plane",
            "descriptors_uniform": True,
            "display": {"description": "", "label": "Record", "plural": "Records"},
            "etag": "etag",
            "instance_count": 0,
            "kind": "record",
            "record_attributes": {},
            "views": [],
        }
        cases = (
            (KindsPageItemsItem, kind, "plane", "records", (1, None)),
            (MetricSample, {"labels": {}, "value": 1}, "name", "sample", (1, None)),
            (ConfigInputHook, {"kind": "gate", "module": "example"}, "priority", 2, (True, "2", None)),
        )
        for model, payload, field, valid, invalid_values in cases:
            self.assertIs(getattr(model.from_dict(payload), field), UNSET)
            self.assertEqual(getattr(model.from_dict({**payload, field: valid}), field), valid)
            for value in invalid_values:
                with self.subTest(model=model, field=field, value=value), self.assertRaisesRegex(TypeError, field):
                    model.from_dict({**payload, field: value})

    def test_scalar_additional_properties_reject_wrong_types(self):
        self.assertEqual(CreateKeyReqLabels.from_dict({"a": "label"}).to_dict(), {"a": "label"})
        with self.assertRaises(TypeError):
            CreateKeyReqLabels.from_dict({"a": 1})

    def test_instance_edit_set_property_limit(self):
        values = {f"key{i}": i for i in range(256)}
        edit_set = PutConfigSettingsBodyType2InstanceEditEditSet.from_dict(values)
        self.assertEqual(edit_set.to_dict(), values)

        with self.subTest(method="from_dict"), self.assertRaises(ValueError):
            PutConfigSettingsBodyType2InstanceEditEditSet.from_dict({**values, "extra": None})
        edit_set.additional_properties["extra"] = None
        with self.subTest(method="to_dict"), self.assertRaises(ValueError):
            edit_set.to_dict()

    def test_required_number_accepts_json_number_types(self):
        for value in (1, 1.5, Decimal("1.25")):
            with self.subTest(value=value):
                self.assertEqual(UnitCountView.from_dict({"unit": "tokens", "count": value}).count, value)
        for value in (True, "1", None):
            with self.subTest(value=value), self.assertRaises(TypeError):
                UnitCountView.from_dict({"unit": "tokens", "count": value})

    def test_audit_recipe_rejects_non_string_scalars_and_elements(self):
        base = {"hash": "a" * 64, "signature": None, "key_id": None}
        for invalid in (42, [42], {}):
            with self.subTest(value=invalid), self.assertRaises((TypeError, ValueError)):
                AuditChainRecordView.from_dict({**base, "seq": invalid})

        payload = {**base, "seq": "42", "group": ["43", {"seq": "44"}]}
        self.assertEqual(AuditChainRecordView.from_dict(payload).to_dict(), payload)

    def test_dynamic_key_grants(self):
        for model, payload in ((CreateKeyReq, {"name": "key"}), (UpdateKeyReq, {})):
            with self.subTest(model=model):
                grants = {"allowed_pools": ["*"], "allowed_llm": ["p1"], "allowed_other": None}
                req = model.from_dict({**payload, **grants})
                self.assertEqual(req.additional_properties, grants)
                self.assertEqual(model.from_dict(req.to_dict()).additional_properties, grants)
                self.assertEqual({key: req.to_dict()[key] for key in grants}, grants)
                with self.assertRaises(ValueError):
                    model.from_dict({**payload, "bogus": "x"})
                with self.assertRaises(ValueError):
                    req["allowed_"] = []
                for invalid in ("*", [1], {"p1": True}):
                    with self.assertRaises(TypeError):
                        model.from_dict({**payload, "allowed_llm": invalid})
                req["allowed_llm"] = None
                self.assertIsNone(req.to_dict()["allowed_llm"])
                req.additional_properties["bogus"] = []
                with self.assertRaises(ValueError):
                    req.to_dict()

    def test_response_key_grants_require_string_items(self):
        base = key_metadata()
        for model, payload in (
            (KeyView, base),
            (CreatedKeyView, {**base, "token": "secret", "group_provisioned": False}),
            (RotatedKeyView, {**base, "token": "secret"}),
        ):
            with self.subTest(model=model):
                grants = {"allowed_pools": ["*"], "allowed_llm": ["p1"], "allowed_other": None}
                extras = {"region": "eu", "tier": 2, "flag": True, "meta": {"nested": [1, "a"]}, "empty": None}
                parsed = model.from_dict({**payload, **grants, **extras})
                self.assertEqual(parsed.additional_properties, {**grants, **extras})
                self.assertEqual({key: parsed.to_dict()[key] for key in (*grants, *extras)}, {**grants, **extras})
                self.assertEqual(parsed["region"], "eu")
                for invalid in ([1], "eu", {"p1": True}):
                    with self.subTest(invalid=invalid), self.assertRaises((TypeError, ValueError)):
                        model.from_dict({**payload, "allowed_llm": invalid})

    def test_required_boolean_rejects_string(self):
        payload = {
            "code": "internal",
            "details": {},
            "message": "failed",
            "reason": None,
            "request_id": "req-1",
            "retryable": False,
        }
        self.assertIs(ErrorError.from_dict(payload).retryable, False)
        with self.assertRaises(TypeError):
            ErrorError.from_dict({**payload, "retryable": "false"})

    def test_json_decoder_rejects_nonfinite_constants(self):
        for token in (b"NaN", b"Infinity", b"-Infinity"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                _decode_json(b'{"value":' + token + b"}")

    def test_ledger_amounts_enforce_decimal_integer_contract(self):
        residual = LedgerResidual(accounted="0", amount="-42", drawn="123456789012345678901234567890")
        self.assertEqual(
            LedgerResidual.from_dict(residual.to_dict()).to_dict(),
            {"accounted": "0", "amount": "-42", "drawn": "123456789012345678901234567890"},
        )
        row_payload = {
            "bucket": "2026-01-01",
            "day": 20260101,
            "lane": "openai/gpt-4",
            "provider": "openai",
            "priced_nanos": "100",
            "priced_micros": "-1",
            "fee_count": 0,
        }
        self.assertEqual(LedgerTotalsRow.from_dict(row_payload).to_dict(), row_payload)

        cell_payload = {
            "bucket": "2026-01-01",
            "dimension": "key",
            "scope": "k1",
            "window": 0,
            "budget": "1000",
            "drawn": "0",
            "released": "0",
            "settled": "0",
            "open_holds": "0",
            "open_slice_remainders": "0",
            "adjustments": "-5",
            "unreconciled": "0",
            "overdraft_carried_in": "0",
            "overdraft_carried_out": "0",
            "cross_window_transfers": "0",
            "disputed": "0",
            "oldest_open_hold_age_secs": 0,
            "open_dispute_count": 0,
            "oldest_dispute_age_secs": 0,
        }
        self.assertEqual(LedgerTotalsCell.from_dict(cell_payload).to_dict(), cell_payload)

        for bad in ("1.5", "1e3", "", "+", "-", "123\n", "abc", "\u0661\u0662"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    LedgerResidual(accounted=bad, amount="0", drawn="0")
                with self.assertRaises(ValueError):
                    LedgerResidual.from_dict({"accounted": "0", "amount": bad, "drawn": "0"})
                with self.assertRaises(ValueError):
                    LedgerTotalsRow.from_dict({**row_payload, "priced_nanos": bad})
                with self.assertRaises(ValueError):
                    LedgerTotalsCell.from_dict({**cell_payload, "drawn": bad})
                residual.drawn = bad
                with self.assertRaises(ValueError):
                    residual.to_dict()
                residual.drawn = "0"

        for non_str in (123, True, None):
            with self.subTest(non_str=non_str):
                with self.assertRaises(TypeError):
                    LedgerResidual(accounted="0", amount=non_str, drawn="0")  # type: ignore[arg-type]
                with self.assertRaises(TypeError):
                    LedgerResidual.from_dict({"accounted": "0", "amount": non_str, "drawn": "0"})

    def test_plane_routes_enforce_numeric_property_names_at_all_boundaries(self):
        routes = ConfigInputPlaneRoutes.from_dict({"0": {}, "42": {}})
        self.assertEqual(routes.to_dict(), {"0": {}, "42": {}})
        routes["7"] = ConfigInputPlaneRoute()
        self.assertEqual(routes.to_dict(), {"0": {}, "42": {}, "7": {"allow_unread_output": False}})

        for bad_key in ("", "abc", "1a", "-1", "1\n", "\u0661"):
            with self.subTest(bad_key=bad_key):
                with self.assertRaises(ValueError):
                    ConfigInputPlaneRoutes.from_dict({bad_key: {}})
                with self.assertRaises(ValueError):
                    routes[bad_key] = ConfigInputPlaneRoute()
                routes.additional_properties[bad_key] = ConfigInputPlaneRoute()
                with self.assertRaises(ValueError):
                    routes.to_dict()
                del routes.additional_properties[bad_key]

        with self.assertRaises(TypeError):
            ConfigInputPlaneRoutes.from_dict({1: {}})  # type: ignore[dict-item]
        with self.assertRaises(TypeError):
            routes[1] = ConfigInputPlaneRoute()  # type: ignore[index]
