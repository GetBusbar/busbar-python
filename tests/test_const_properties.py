import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_healthz, post_keys_id_rotate
from busbar_admin.models import Error, MutationAppliedError
from tests.wire_fixtures import error_body


class ConstProperties(unittest.TestCase):
    def test_health_constant_error_omits_rejected_payload(self):
        payload = "<html>" + "proxy error " * 1024 + "</html>"
        client = AuthenticatedClient(
            base_url="https://example.test",
            token="dummy",
            httpx_args={"transport": httpx2.MockTransport(lambda request: httpx2.Response(200, text=payload))},
        )
        with client, self.assertRaises(ValueError) as raised:
            get_healthz.sync(client=client)

        self.assertEqual(str(raised.exception), "response_200 must match const 'ok'")
        self.assertNotIn(payload, str(raised.exception))

    def test_credential_recoverable_requires_boolean_false(self):
        payload = {
            **error_body("mutation_applied", "readback failed after commit"),
            "effect": "applied",
            "operation": "key.rotate",
            "resource": "key:key-1",
            "recovery": "rotate_with_new_action",
            "credential_recoverable": False,
        }

        result = MutationAppliedError.from_dict(payload)
        self.assertIs(result.credential_recoverable, False)
        self.assertIs(result.to_dict()["credential_recoverable"], False)

        for value in (0, 0.0, True):
            with self.subTest(value=value, type=type(value).__name__):
                with self.assertRaisesRegex(ValueError, "credential_recoverable"):
                    MutationAppliedError.from_dict({**payload, "credential_recoverable": value})

        client = AuthenticatedClient(base_url="https://example.test", token="dummy")
        response = httpx2.Response(409, json={**payload, "credential_recoverable": True})
        result = post_keys_id_rotate._build_response(client=client, response=response)
        self.assertEqual(result.status_code, 409)
        self.assertIsInstance(result.parsed, Error)
        self.assertEqual(result.parsed.error.code, "mutation_applied")
