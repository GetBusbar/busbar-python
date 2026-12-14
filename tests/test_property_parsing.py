import unittest

from busbar_admin.models import AuditChainRecordView, BuildInfo, CreateKeyReq, InfoView, UsageView
from busbar_admin.types import UNSET
from tests.test_wire_compatibility import INFO, USAGE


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

    def test_audit_recipe_rejects_non_string_scalars_and_elements(self):
        base = {"hash": "a" * 64, "signature": None, "key_id": None}
        for invalid in (42, [42], {}):
            with self.subTest(value=invalid), self.assertRaises((TypeError, ValueError)):
                AuditChainRecordView.from_dict({**base, "seq": invalid})

        payload = {**base, "seq": "42", "group": ["43", {"seq": "44"}]}
        self.assertEqual(AuditChainRecordView.from_dict(payload).to_dict(), payload)
