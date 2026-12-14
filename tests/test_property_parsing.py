import unittest
from decimal import Decimal

from busbar_admin.models import (
    AuditChainRecordView,
    BuildInfo,
    CreatedKeyView,
    ConfigInputHook,
    CreateKeyReq,
    CreateKeyReqLabels,
    ErrorError,
    InfoView,
    KeyView,
    KindsPageItemsItem,
    MetricSample,
    RotatedKeyView,
    UnitCountView,
    UpdateKeyReq,
    UsageView,
)
from busbar_admin.types import UNSET, _decode_json
from tests.test_wire_compatibility import INFO, USAGE
from tests.wire_fixtures import key_metadata


class PropertyParsing(unittest.TestCase):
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
                parsed = model.from_dict({**payload, **grants})
                self.assertEqual(parsed.additional_properties, grants)
                self.assertEqual({key: parsed.to_dict()[key] for key in grants}, grants)
                with self.assertRaises(TypeError):
                    model.from_dict({**payload, "allowed_llm": [1]})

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
