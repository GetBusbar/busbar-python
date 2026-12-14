import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_hooks
from busbar_admin.models import HookHealthView, HookView, PageHookView
from busbar_admin.types import UNSET
from tests.wire_fixtures import hook_metadata


HEALTH = {
    "name": "hook", "transport": {"kind": "none", "target": None}, "reachable": False, "detail": None,
}
CASES = (
    ("projected", "next", 10, True, False),
    ("empty projected page", "next", 10, True, True),
    ("unprojected", UNSET, UNSET, False, False),
    ("empty unprojected page", UNSET, UNSET, False, True),
    ("unprojected with explicit pagination", "next", 10, False, False),
)


class HookPageAssertions:
    def client(self, *, cursor=UNSET, limit=UNSET, projected=False, empty=False, defaults=None):
        hook = hook_metadata()
        if projected:
            hook["health"] = HEALTH
        payload = {"items": [] if empty else [hook], "next_cursor": None}
        expected = {**(defaults or {})}
        if cursor is not UNSET:
            expected["cursor"] = cursor
        if limit is not UNSET:
            expected["limit"] = str(limit)

        def handle(request):
            self.assertEqual(request.method, "GET")
            self.assertEqual(request.url.path, "/api/v1/admin/hooks")
            self.assertEqual(dict(request.url.params), expected)
            return httpx2.Response(200, json=payload)

        return AuthenticatedClient(
            base_url="https://example.test", token="admin",
            httpx_args={"transport": httpx2.MockTransport(handle), "params": defaults},
        )

    def assert_page(self, result, *, projected, empty):
        self.assertIsInstance(result, PageHookView)
        self.assertIsNone(result.next_cursor)
        if empty:
            self.assertEqual(result.items, [])
            return
        self.assertEqual(len(result.items), 1)
        hook = result.items[0]
        self.assertIsInstance(hook, HookView)
        self.assertEqual(hook.name, "hook")
        self.assertEqual(hook.settings_keys, ["token"])
        if projected:
            self.assertIsInstance(hook.health, HookHealthView)
            self.assertFalse(hook.health.reachable)
            self.assertEqual(hook.health.to_dict(), HEALTH)
        else:
            self.assertIs(hook.health, UNSET)


class HookPageResponse(HookPageAssertions, unittest.TestCase):
    def test_sync_parses_typed_pages(self):
        for name, cursor, limit, projected, empty in CASES:
            with self.subTest(case=name), self.client(
                cursor=cursor, limit=limit, projected=projected, empty=empty,
            ) as client:
                self.assert_page(get_hooks.sync(client=client, cursor=cursor, limit=limit),
                                 projected=projected, empty=empty)

    def test_client_default_and_explicit_pagination_are_preserved(self):
        for limit in (UNSET, 5):
            with self.subTest(limit=limit), self.client(
                limit=limit, empty=True, defaults={"cursor": "default", "limit": "10"},
            ) as client:
                self.assert_page(get_hooks.sync(client=client, limit=limit), projected=False, empty=True)

    def test_live_fields_parse_without_request_context(self):
        response = httpx2.Response(200, json={
            "items": [{**hook_metadata(), "health": HEALTH}], "next_cursor": None,
        })
        result = get_hooks._parse_response(client=AuthenticatedClient(base_url="https://example.test", token="admin"),
                                           response=response)
        self.assert_page(result, projected=True, empty=False)

    def test_partial_projection_is_rejected(self):
        client = AuthenticatedClient(base_url="https://example.test", token="admin")
        health = {key: value for key, value in HEALTH.items() if key != "reachable"}
        response = httpx2.Response(200, json={
            "items": [{**hook_metadata(), "health": health}], "next_cursor": None,
        })
        with self.assertRaises((KeyError, TypeError, ValueError)):
            get_hooks._parse_response(client=client, response=response)


class AsyncHookPageResponse(HookPageAssertions, unittest.IsolatedAsyncioTestCase):
    async def test_async_parses_typed_pages(self):
        for name, cursor, limit, projected, empty in CASES:
            with self.subTest(case=name):
                async with self.client(cursor=cursor, limit=limit, projected=projected, empty=empty) as client:
                    self.assert_page(await get_hooks.asyncio(client=client, cursor=cursor, limit=limit),
                                     projected=projected, empty=empty)
