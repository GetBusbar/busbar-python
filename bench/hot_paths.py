"""Per-call CPU and allocation benchmark for the generated admin SDK.

Drives real generated endpoint functions through the real client and httpx stack
against an in-memory ``httpx2.MockTransport`` that returns canned bodies, so the
numbers are SDK + httpx cost only (no sockets).

    python bench/hot_paths.py [filter]
    python bench/hot_paths.py --iterations <case> <n>

Reports, per case: best-of-rounds wall/CPU time per call, and with
``tracemalloc``: net retained bytes per call (positive live-snapshot delta),
peak traced memory per call, and the number of live blocks retained per call.
"""

from __future__ import annotations

import asyncio
import gc
import json
import sys
import time
import tracemalloc
from collections.abc import Callable, Iterator
from contextlib import ExitStack, contextmanager
from pathlib import Path
from typing import Any

import httpx2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from busbar_admin import AuthenticatedClient  # noqa: E402
from busbar_admin.api.default import (  # noqa: E402
    get_audit,
    get_info,
    get_keys,
    get_keys_id,
    get_usage,
    patch_keys_id,
)
from busbar_admin.models import AuditPageView, Error, InfoView, KeyPageView, KeyView, UpdateKeyReq, UsageView  # noqa: E402

_FORMAT_BOUNDS = {
    "int8": (-128, 127),
    "int16": (-32768, 32767),
    "int32": (-2147483648, 2147483647),
    "int64": (-9223372036854775808, 9223372036854775807),
    "uint8": (0, 255),
    "uint16": (0, 65535),
    "uint32": (0, 4294967295),
    "uint64": (0, 18446744073709551615),
    "uint": (0, 18446744073709551615),
}

SCHEMA = json.loads((ROOT / "openapi.json").read_text(encoding="utf-8"))
COMPONENTS = SCHEMA["components"]["schemas"]


def sample(schema: dict[str, Any], rows: int, seed: list[int], depth: int = 0) -> Any:
    """A deterministic instance of ``schema`` with ``rows`` items in each top-level array."""
    seed[0] += 1
    n = seed[0]
    if "$ref" in schema:
        return sample(COMPONENTS[schema["$ref"].rsplit("/", 1)[1]], rows, seed, depth)
    for key in ("oneOf", "anyOf"):
        if key in schema:
            options = [o for o in schema[key] if o.get("type") != "null"]
            return sample(options[0] if options else {"type": "null"}, rows, seed, depth)
    if "allOf" in schema:
        merged: dict[str, Any] = {"type": "object", "properties": {}, "required": []}
        for part in schema["allOf"]:
            part = COMPONENTS[part["$ref"].rsplit("/", 1)[1]] if "$ref" in part else part
            merged["properties"].update(part.get("properties", {}))
            merged["required"] += part.get("required", [])
        return sample(merged, rows, seed, depth)
    if "const" in schema:
        return schema["const"]
    if "enum" in schema:
        return schema["enum"][n % len(schema["enum"])]
    kind = schema.get("type", "object")
    if isinstance(kind, list):
        kind = next((k for k in kind if k != "null"), "null")
    if kind == "object":
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties")
        result = {name: sample(sub, rows, seed, depth + 1) for name, sub in props.items()}
        if isinstance(extra, dict) and extra:
            for i in range(2):
                result[f"extra-{n}-{i}"] = sample(extra, rows, seed, depth + 1)
        elif not props and extra is not False and depth < 4:
            result = {"label": f"v{n}", "team": "core"}
        return result
    if kind == "array":
        count = rows if depth <= 2 else 2
        if "minItems" in schema:
            count = max(count, int(schema["minItems"]))
        if "maxItems" in schema:
            count = min(count, int(schema["maxItems"]))
        return [sample(schema.get("items", {}), rows, seed, depth + 1) for _ in range(count)]
    if kind == "string":
        pat = schema.get("pattern")
        if pat == "^[0-9a-f]{32}$":
            return f"{n:032x}"
        if pat == "^[0-9a-f]{40}$":
            return f"{n:040x}"
        if pat == "^[0-9a-f]{64}$":
            return f"{n:064x}"
        if pat == "^[0-9a-f]{128}$":
            return f"{n:0128x}"
        if pat == "^[0-9a-f]{16}$":
            return f"{n:016x}"
        if pat == "^[0-9a-f]{24}$":
            return f"{n:024x}"
        if pat == "^BUSBAR-[0-9]{4}$":
            return f"BUSBAR-{n % 10000:04d}"
        if pat == "^sha256:[0-9a-f]{64}$":
            return f"sha256:{n:064x}"
        if pat == "^dep_[0-9a-f]{32}$":
            return f"dep_{n:032x}"
        if pat == "^node_[0-9a-f]{16}$":
            return f"node_{n:016x}"
        if pat == "^[a-z][a-z0-9_]{0,31}$":
            return f"kind_{n}"
        return f"value-{n}"
    if kind == "integer":
        fmt_min, fmt_max = _FORMAT_BOUNDS.get(schema.get("format"), (None, None))
        lo_candidates = [v for v in (fmt_min, schema.get("minimum")) if v is not None]
        if "exclusiveMinimum" in schema:
            lo_candidates.append(int(schema["exclusiveMinimum"]) + 1)
        lo = max(lo_candidates) if lo_candidates else 0
        hi_candidates = [v for v in (fmt_max, schema.get("maximum")) if v is not None]
        if "exclusiveMaximum" in schema:
            hi_candidates.append(int(schema["exclusiveMaximum"]) - 1)
        hi = min(hi_candidates) if hi_candidates else None
        val = 1_700_000_000 + n
        if val < lo:
            val = lo + n
        if hi is not None and val > hi:
            span = hi - lo + 1
            val = lo + (n % span) if span > 0 else hi
        return int(val)
    if kind == "number":
        return n + 0.5
    if kind == "boolean":
        return n % 2 == 0
    return None


def body(name: str, rows: int = 1) -> bytes:
    return json.dumps(sample(COMPONENTS[name], rows, [0]), separators=(",", ":")).encode()


ERROR = (
    b'{"code":"BUSBAR-0001","error":{"code":"invalid_request","message":"limit must be a positive integer",'
    b'"reason":null,"request_id":"request-1","retryable":false,"details":{}}}'
)


# A real transport hands the body over as a stream in socket-read sized pieces (httpcore reads
# 64 KiB at a time). `content=` would make httpx read the body eagerly and skip the SDK reader.
READ_SIZE = 64 * 1024


class _Stream(httpx2.SyncByteStream):
    def __init__(self, payload: bytes) -> None:
        self.payload = payload

    def __iter__(self):
        view = self.payload
        for start in range(0, len(view), READ_SIZE):
            yield view[start : start + READ_SIZE]


class _AsyncStream(httpx2.AsyncByteStream):
    def __init__(self, payload: bytes) -> None:
        self.payload = payload

    async def __aiter__(self):
        view = self.payload
        for start in range(0, len(view), READ_SIZE):
            yield view[start : start + READ_SIZE]


def client_for(payload: bytes, status: int = 200) -> AuthenticatedClient:
    headers = [(b"content-type", b"application/json"), (b"content-length", str(len(payload)).encode())]

    def handle(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(status, headers=headers, stream=_Stream(payload))

    return AuthenticatedClient(
        base_url="http://admin.test",
        token="t" * 32,
        httpx_args={"transport": httpx2.MockTransport(handle)},
    )


def async_client_for(payload: bytes, status: int = 200) -> AuthenticatedClient:
    headers = [(b"content-type", b"application/json"), (b"content-length", str(len(payload)).encode())]

    async def handle(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(status, headers=headers, stream=_AsyncStream(payload))

    return AuthenticatedClient(
        base_url="http://admin.test",
        token="t" * 32,
        httpx_args={"transport": httpx2.MockTransport(handle)},
    )


@contextmanager
def cases() -> Iterator[dict[str, tuple[Callable[[], Any], int]]]:
    with ExitStack() as stack:
        info_payload = body("InfoView")
        key_payload = body("KeyView")
        keys_payload = body("KeyPageView", 200)
        usage_payload = body("UsageView", 200)
        audit_payload = body("AuditPageView", 200)
        update_payload = body("UpdateKeyReq")
        for model_cls, raw_payload in (
            (InfoView, info_payload),
            (KeyView, key_payload),
            (KeyPageView, keys_payload),
            (UsageView, usage_payload),
            (AuditPageView, audit_payload),
            (UpdateKeyReq, update_payload),
        ):
            model_cls.from_dict(json.loads(raw_payload))
        Error.from_dict(json.loads(ERROR))
        info = stack.enter_context(client_for(info_payload))
        key = stack.enter_context(client_for(key_payload))
        keys = stack.enter_context(client_for(keys_payload))
        usage = stack.enter_context(client_for(usage_payload))
        audit = stack.enter_context(client_for(audit_payload))
        error = stack.enter_context(client_for(ERROR, 400))
        response = get_keys.sync_detailed(client=error, limit=1)
        if not isinstance(response.parsed, Error):
            raise RuntimeError(f"expected Error response, got {type(response.parsed).__name__}")
        update = UpdateKeyReq.from_dict(json.loads(update_payload))
        async_info = async_client_for(info_payload)
        loop = asyncio.new_event_loop()
        stack.callback(loop.close)
        loop.run_until_complete(async_info.__aenter__())
        stack.callback(lambda: loop.run_until_complete(async_info.__aexit__(None, None, None)))

        def run_async() -> Any:
            return loop.run_until_complete(get_info.asyncio_detailed(client=async_info))

        floor_headers = [(b"content-type", b"application/json"), (b"content-length", str(len(info_payload)).encode())]

        def handle_floor(request: httpx2.Request) -> httpx2.Response:
            return httpx2.Response(200, headers=floor_headers, stream=_Stream(info_payload))

        floor = stack.enter_context(
            httpx2.Client(
                base_url="http://admin.test",
                headers={"Authorization": f"Bearer {'t' * 32}"},
                transport=httpx2.MockTransport(handle_floor),
            )
        )

        def httpx_floor() -> Any:
            # The same request and JSON decode through a bare HTTPX2 client.
            response = floor.get("/api/v1/admin/info")
            return response.json()

        yield {
            "httpx_floor": (httpx_floor, 2000),
            "info": (lambda: get_info.sync_detailed(client=info), 2000),
            "info_async": (run_async, 1000),
            "key_by_id": (lambda: get_keys_id.sync_detailed("key/1.a", client=key), 2000),
            "key_patch": (lambda: patch_keys_id.sync_detailed("key-1", client=key, body=update), 2000),
            "keys_200": (lambda: get_keys.sync_detailed(client=keys, limit=200), 100),
            "usage_200": (lambda: get_usage.sync_detailed(client=usage), 50),
            "audit_200": (lambda: get_audit.sync_detailed(client=audit), 100),
            "error_400": (lambda: get_keys.sync_detailed(client=error, limit=1), 2000),
        }


def measure(fn: Callable[[], Any], n: int, rounds: int = 7) -> tuple[float, float, int, int, int]:
    for _ in range(max(10, n // 10)):
        fn()
    best_wall = best_cpu = float("inf")
    for _ in range(rounds):
        gc.collect()
        w0, c0 = time.perf_counter(), time.thread_time()
        for _ in range(n):
            fn()
        c1, w1 = time.thread_time(), time.perf_counter()
        best_wall = min(best_wall, (w1 - w0) / n)
        best_cpu = min(best_cpu, (c1 - c0) / n)
    # Allocation accounting: total bytes and block count allocated per call, from
    # a trace that keeps every block alive until the snapshot (gc off, results kept).
    m = max(1, min(n, 50))
    gc.collect()
    gc.disable()
    tracemalloc.start(1)
    keep = []
    tracemalloc.reset_peak()
    base, _ = tracemalloc.get_traced_memory()
    snap0 = tracemalloc.take_snapshot()
    for _ in range(m):
        keep.append(fn())
    _, peak = tracemalloc.get_traced_memory()
    snap1 = tracemalloc.take_snapshot()
    tracemalloc.stop()
    gc.enable()
    stats = snap1.compare_to(snap0, "lineno")
    live_blocks = sum(s.count_diff for s in stats if s.count_diff > 0) // m
    live_bytes = sum(s.size_diff for s in stats if s.size_diff > 0) // m
    del keep
    # Peak transient memory for one call (result dropped).
    gc.collect()
    tracemalloc.start(1)
    base, _ = tracemalloc.get_traced_memory()
    tracemalloc.reset_peak()
    fn()
    _, peak1 = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return best_wall, best_cpu, live_blocks, live_bytes, peak1 - base


def main() -> None:
    with cases() as benchmarks:
        if len(sys.argv) == 4 and sys.argv[1] == "--iterations":
            # Run one case a fixed number of times and nothing else, for external counters
            # (`/usr/bin/time -l` instructions retired, memray allocation totals).
            fn, _ = benchmarks[sys.argv[2]]
            fn()  # warm one request, so n=0 subtracts it
            for _ in range(int(sys.argv[3])):
                fn()
            return
        selected = sys.argv[1] if len(sys.argv) > 1 else ""
        print(f"python {sys.version.split()[0]}  httpx {httpx2.__version__}")
        print(f"{'case':<12} {'wall us':>10} {'cpu us':>10} {'kept blk':>9} {'kept B':>10} {'peak B':>10}")
        for name, (fn, n) in benchmarks.items():
            if selected and selected not in name:
                continue
            wall, cpu, blocks, kept, peak = measure(fn, n)
            print(f"{name:<12} {wall * 1e6:>10.1f} {cpu * 1e6:>10.1f} {blocks:>9} {kept:>10} {peak:>10}")


if __name__ == "__main__":
    main()
