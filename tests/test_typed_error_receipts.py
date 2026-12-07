import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import delete_keys_id, patch_keys_id, post_adjust, post_keys_id_rotate
from busbar_admin.models import (
    AdjustmentActionInFlightError,
    Error,
    MutationAppliedError,
    MutationAppliedErrorOperation,
    MutationAppliedErrorRecovery,
)


KEY_OPERATIONS = (
    (delete_keys_id, MutationAppliedErrorOperation.KEY_DELETE, MutationAppliedErrorRecovery.REREAD_RESOURCE),
    (patch_keys_id, MutationAppliedErrorOperation.KEY_PATCH, MutationAppliedErrorRecovery.REREAD_RESOURCE),
    (
        post_keys_id_rotate,
        MutationAppliedErrorOperation.KEY_ROTATE,
        MutationAppliedErrorRecovery.ROTATE_WITH_NEW_ACTION,
    ),
)


class TypedErrorReceipts(unittest.TestCase):
    def setUp(self):
        self.client = AuthenticatedClient(base_url="https://example.test", token="admin")

    def test_key_409_preserves_typed_applied_receipt(self):
        for endpoint, operation, recovery in KEY_OPERATIONS:
            with self.subTest(endpoint=endpoint.__name__):
                payload = {
                    "error": {"code": "mutation_applied", "message": "readback failed after commit"},
                    "effect": "applied",
                    "operation": operation.value,
                    "resource": "key:key-1",
                    "recovery": recovery.value,
                    "credential_recoverable": False,
                }
                response = httpx2.Response(409, json=payload)
                result = endpoint._parse_response(client=self.client, response=response)
                self.assertIsInstance(result, MutationAppliedError)
                self.assertEqual(result.error.code, "mutation_applied")
                self.assertEqual(result.effect, "applied")
                self.assertIs(result.operation, operation)
                self.assertEqual(result.resource, "key:key-1")
                self.assertIs(result.recovery, recovery)
                self.assertFalse(result.credential_recoverable)
                detailed = endpoint._build_response(client=self.client, response=response)
                self.assertEqual(detailed.status_code, 409)
                self.assertIsInstance(detailed.parsed, MutationAppliedError)

    def test_adjust_errors_preserve_typed_in_flight_receipt(self):
        for status in (400, 409, 503):
            with self.subTest(status=status):
                payload = {
                    "error": {"code": "action_in_flight", "message": "action outcome is unresolved"},
                    "operation_id": "action-1",
                    "effect": "unknown",
                    "recovery": "reconcile_ledger_recovery",
                }
                response = httpx2.Response(status, json=payload)
                result = post_adjust._parse_response(client=self.client, response=response)
                self.assertIsInstance(result, AdjustmentActionInFlightError)
                self.assertEqual(result.error.code, "action_in_flight")
                self.assertEqual(result.operation_id, "action-1")
                self.assertEqual(result.effect, "unknown")
                self.assertEqual(result.recovery, "reconcile_ledger_recovery")
                detailed = post_adjust._build_response(client=self.client, response=response)
                self.assertEqual(detailed.status_code, status)
                self.assertIsInstance(detailed.parsed, AdjustmentActionInFlightError)

    def test_key_409_generic_and_incomplete_envelopes_remain_errors(self):
        for endpoint, operation, recovery in KEY_OPERATIONS:
            payload = {
                "error": {"code": "mutation_applied", "message": "incomplete receipt"},
                "effect": "applied",
                "operation": operation.value,
                "resource": "key:key-1",
                "recovery": recovery.value,
                "credential_recoverable": False,
            }
            variants = [{"error": {"code": "conflict", "message": "ordinary conflict"}}]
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

    def test_adjust_generic_and_incomplete_envelopes_remain_errors(self):
        payload = {
            "error": {"code": "action_in_flight", "message": "incomplete receipt"},
            "operation_id": "action-1",
            "effect": "unknown",
            "recovery": "reconcile_ledger_recovery",
        }
        variants = [{"error": {"code": "unavailable", "message": "ordinary error"}}]
        variants.extend(
            {key: value for key, value in payload.items() if key != missing}
            for missing in ("operation_id", "effect", "recovery")
        )
        for status in (400, 409, 503):
            for variant in variants:
                with self.subTest(status=status, payload=variant):
                    response = httpx2.Response(status, json=variant)
                    result = post_adjust._parse_response(client=self.client, response=response)
                    self.assertIsInstance(result, Error)
                    self.assertEqual(result.error.code, variant["error"]["code"])
