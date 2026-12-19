import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_operations_key, post_plane_record_write
from busbar_admin.models import Error, OperationView
from tests.wire_fixtures import error_body


class OperationReceipts(unittest.TestCase):
    def test_operation_lookup_key_length_before_encoding(self):
        kwargs = get_operations_key._get_kwargs("é" * 128)
        self.assertEqual(kwargs["url"], "/api/v1/admin/operations/" + "%C3%A9" * 128)
        for key in ("", "k" * 129):
            with self.subTest(length=len(key)), self.assertRaises(ValueError):
                get_operations_key._get_kwargs(key)

    def test_operation_lookup_preserves_typed_outcomes(self):
        for state, status in (("in_flight", None), ("rejected", 409), ("applied", 200)):
            with self.subTest(state=state):
                payload = {
                    "idempotency_key": "retry-key",
                    "principal": "operator",
                    "operation_id": "operation-1",
                    "state": state,
                    "status": status,
                    "request_sha256": "a" * 64,
                    "received_at": 1700000000,
                    "completed_at": None if status is None else 1700000001,
                    "config_generation": None,
                    "audit_seq": None,
                    "response": None,
                    "result": None,
                }

                def handle(request):
                    self.assertEqual(request.method, "GET")
                    self.assertEqual(request.url.path, "/api/v1/admin/operations/retry-key")
                    return httpx2.Response(200, json=payload, headers={"cache-control": "no-store"})

                client = AuthenticatedClient(
                    base_url="https://example.test", token="admin",
                    httpx_args={"transport": httpx2.MockTransport(handle)},
                )
                with client:
                    response = get_operations_key.sync_detailed("retry-key", client=client)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.headers["cache-control"], "no-store")
                self.assertIsInstance(response.parsed, OperationView)
                self.assertEqual(response.parsed.to_dict(), payload)

    def test_documented_failures_preserve_ordinary_and_in_flight_errors(self):
        client = AuthenticatedClient(base_url="https://example.test", token="admin")
        for status in (400, 409, 503):
            for code in ("unavailable", "action_in_flight"):
                with self.subTest(status=status, code=code):
                    payload = error_body(code, "operation outcome is unresolved")
                    response = httpx2.Response(status, json=payload, headers={"retry-after": "10"})
                    detailed = post_plane_record_write._build_response(client=client, response=response)
                    self.assertEqual(detailed.status_code, status)
                    self.assertEqual(detailed.headers["retry-after"], "10")
                    self.assertIsInstance(detailed.parsed, Error)
                    self.assertEqual(detailed.parsed.error.code, code)
                    self.assertEqual(detailed.parsed.to_dict(), payload)
