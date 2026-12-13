import unittest

import httpx2

from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_pools
from busbar_admin.models import (
    PagePoolDetailView,
    PagePoolView,
    PoolDetailView,
    PoolMemberStatusView,
    PoolMemberView,
    PoolView,
)
from busbar_admin.types import UNSET


def pool_page(*, detailed=False, empty=False):
    member = {"model": "model-a", "weight": 2}
    if detailed:
        member.update(
            usable=False,
            cooldown_remaining_seconds=12,
            available_concurrency=3,
            inflight=1,
            latency_ms=42.5,
            ok=10,
            err=2,
            dead=False,
            trip_count=1,
            last_trip_at=1700000000,
        )
    return {
        "items": [] if empty else [{"name": "primary", "members": [member]}],
        "next_cursor": None,
    }


CASES = (
    ("detail", "true", True, False),
    ("empty detail", "true", True, True),
    ("default summary", UNSET, False, False),
    ("empty default summary", UNSET, False, True),
    ("explicit summary", "false", False, False),
    ("empty explicit summary", "false", False, True),
    ("old server summary", "true", False, False),
)


class PoolResponseAssertions:
    def assert_pool_response(self, result, *, detailed, empty):
        self.assertIsInstance(result, PagePoolDetailView if detailed else PagePoolView)
        self.assertIsNone(result.next_cursor)
        if empty:
            self.assertEqual(result.items, [])
            return
        self.assertEqual(len(result.items), 1)
        pool = result.items[0]
        self.assertIsInstance(pool, PoolDetailView if detailed else PoolView)
        self.assertEqual(pool.name, "primary")
        self.assertEqual(len(pool.members), 1)
        member = pool.members[0]
        self.assertIsInstance(member, PoolMemberStatusView if detailed else PoolMemberView)
        self.assertEqual(member.model, "model-a")
        self.assertEqual(member.weight, 2)
        if detailed:
            self.assertFalse(member.usable)
            self.assertEqual(member.cooldown_remaining_seconds, 12)
            self.assertEqual(member.available_concurrency, 3)
            self.assertEqual(member.inflight, 1)
            self.assertEqual(member.latency_ms, 42.5)
            self.assertEqual(member.ok, 10)
            self.assertEqual(member.err, 2)
            self.assertFalse(member.dead)
            self.assertEqual(member.trip_count, 1)
            self.assertEqual(member.last_trip_at, 1700000000)

    def transport(self, detail, payload):
        def handle(request):
            self.assertEqual(request.method, "GET")
            self.assertEqual(request.url.path, "/api/v1/admin/pools")
            self.assertEqual(dict(request.url.params), {} if detail is UNSET else {"detail": detail})
            return httpx2.Response(200, json=payload)

        return httpx2.MockTransport(handle)


class PoolDetailResponse(PoolResponseAssertions, unittest.TestCase):
    def test_sync_pool_list_selects_typed_response(self):
        for name, detail, detailed, empty in CASES:
            with self.subTest(name=name):
                client = AuthenticatedClient(
                    base_url="https://example.test",
                    token="admin",
                    httpx_args={"transport": self.transport(detail, pool_page(detailed=detailed, empty=empty))},
                )
                with client:
                    result = get_pools.sync(client=client, detail=detail)
                self.assert_pool_response(result, detailed=detailed, empty=empty)

    def test_effective_query_from_client_defaults_selects_empty_detail(self):
        client = AuthenticatedClient(
            base_url="https://example.test", token="admin",
            httpx_args={
                "params": {"detail": "true"},
                "transport": httpx2.MockTransport(
                    lambda request: httpx2.Response(200, json=pool_page(detailed=True, empty=True))
                ),
            },
        )
        with client:
            self.assert_pool_response(get_pools.sync(client=client), detailed=True, empty=True)
            self.assert_pool_response(get_pools.sync(client=client, detail="false"), detailed=False, empty=True)

    def test_live_fields_select_detail_without_projection_context(self):
        client = AuthenticatedClient(base_url="https://example.test", token="admin")
        response = httpx2.Response(200, json=pool_page(detailed=True))
        self.assert_pool_response(get_pools._parse_response(client=client, response=response), detailed=True, empty=False)

    def test_partial_detail_reports_invalid_member(self):
        data = pool_page(detailed=True)
        del data["items"][0]["members"][0]["trip_count"]
        client = AuthenticatedClient(
            base_url="https://example.test", token="admin",
            httpx_args={"transport": self.transport("true", data)},
        )
        with client, self.assertRaisesRegex(ValueError, r"items\[0\]\.members\[0\].*trip_count"):
            get_pools.sync(client=client, detail="true")


class AsyncPoolDetailResponse(PoolResponseAssertions, unittest.IsolatedAsyncioTestCase):
    async def test_async_pool_list_selects_typed_response(self):
        for name, detail, detailed, empty in CASES:
            with self.subTest(name=name):
                client = AuthenticatedClient(
                    base_url="https://example.test",
                    token="admin",
                    httpx_args={"transport": self.transport(detail, pool_page(detailed=detailed, empty=empty))},
                )
                async with client:
                    result = await get_pools.asyncio(client=client, detail=detail)
                self.assert_pool_response(result, detailed=detailed, empty=empty)
