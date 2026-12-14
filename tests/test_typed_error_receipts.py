import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import delete_keys_id, patch_keys_id, post_keys_id_rotate
from busbar_admin.models import Error, MutationAppliedError
from tests.wire_fixtures import error_body


KEY_OPERATIONS = (
    (delete_keys_id, "key.delete", "reread_resource"),
    (patch_keys_id, "key.patch", "reread_resource"),
    (post_keys_id_rotate, "key.rotate", "rotate_with_new_action"),
)


class TypedErrorReceipts(unittest.TestCase):
    def setUp(self):
        self.client = AuthenticatedClient(base_url="https://example.test", token="admin")

    def test_key_409_preserves_typed_applied_receipt(self):
        for endpoint, operation, recovery in KEY_OPERATIONS:
            with self.subTest(endpoint=endpoint.__name__):
                payload = {
                    **error_body("mutation_applied", "readback failed after commit"),
                    "effect": "applied",
                    "operation": operation,
                    "resource": "key:key-1",
                    "recovery": recovery,
                    "credential_recoverable": False,
                }
                response = httpx2.Response(409, json=payload)
                result = endpoint._parse_response(client=self.client, response=response)
                self.assertIsInstance(result, MutationAppliedError)
                self.assertEqual(result.error.code, "mutation_applied")
                self.assertEqual(result.effect, "applied")
                self.assertEqual(result.operation, operation)
                self.assertEqual(result.resource, "key:key-1")
                self.assertEqual(result.recovery, recovery)
                self.assertFalse(result.credential_recoverable)
                detailed = endpoint._build_response(client=self.client, response=response)
                self.assertEqual(detailed.status_code, 409)
                self.assertIsInstance(detailed.parsed, MutationAppliedError)

    def test_key_409_generic_and_incomplete_envelopes_remain_errors(self):
        for endpoint, operation, recovery in KEY_OPERATIONS:
            payload = {
                **error_body("mutation_applied", "incomplete receipt"),
                "effect": "applied",
                "operation": operation,
                "resource": "key:key-1",
                "recovery": recovery,
                "credential_recoverable": False,
            }
            variants = [error_body("conflict", "ordinary conflict")]
            variants.extend(
                {key: value for key, value in payload.items() if key != missing}
                for missing in ("effect", "operation", "resource", "recovery", "credential_recoverable")
            )
            for variant in variants:
                with self.subTest(endpoint=endpoint.__name__, payload=variant):
                    response = httpx2.Response(409, json=variant)
                    result = endpoint._parse_response(client=self.client, response=response)
                    self.assertIsInstance(result, Error)
                    self.assertEqual(result.error.code, variant["error"]["code"])
