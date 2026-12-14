import unittest

from busbar_admin.models import HookView
from busbar_admin.types import UNSET
from tests.wire_fixtures import hook_metadata


class OptionalProjections(unittest.TestCase):
    def test_unrequested_health_stays_absent(self):
        hook = HookView.from_dict(hook_metadata())
        self.assertIs(hook.health, UNSET)
        self.assertNotIn("health", hook.to_dict())

    def test_projected_health_preserves_explicit_null(self):
        payload = {**hook_metadata(), "health": None}
        hook = HookView.from_dict(payload)
        self.assertIsNone(hook.health)
        self.assertEqual(hook.to_dict(), payload)
