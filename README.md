# busbar-admin (Python SDK)

A typed Python client for the **Busbar Admin API** (`/api/v1/admin`).

The client is generated from the typed OpenAPI 3.1 schema in
[`openapi.json`](./openapi.json) with
[`openapi-python-client`](https://github.com/openapi-generators/openapi-python-client),
with typed response models such as `InfoView` and `UsageView`.

> **PyPI package name:** `busbar-admin`.
> (`busbar` is already taken on PyPI, so the admin SDK ships as `busbar-admin`.)

## Versioning

The SDK version is **`0.5.0`**. Its semantic version tracks independently of the
Engine OpenAPI `info.version`. Each SDK release targets a published
`/api/v1/admin` schema. This snapshot targets
Engine 1.6.0 (revision `9e99db22`).

## Install

```bash
pip install busbar-admin
```

## Usage

Authenticate to the admin API with an `Authorization: Bearer` header.
`AuthenticatedClient` sends this header when you supply your token.

```python
from busbar_admin import AuthenticatedClient
from busbar_admin.api.default import get_api_v1_admin_info
from busbar_admin.models import InfoView

client = AuthenticatedClient(
    base_url="http://localhost:8081",
    token="YOUR_ADMIN_TOKEN",
)

with client as client:
    response = get_api_v1_admin_info.sync_detailed(client=client)
    info = response.parsed
    if not isinstance(info, InfoView):
        raise RuntimeError(f"Admin info failed (HTTP {response.status_code})")
    print("busbar version:", info.version)                 # -> "1.6.0"
    print("ready:", info.readiness.ready)
    print("config generation:", info.config_generation)
```

Async is available too (`get_api_v1_admin_info.asyncio` / `.asyncio_detailed`).

Use `get_audit_stream.stream_sync` or `get_records_stream.stream_sync` as a
context manager to iterate over live SSE frames. For async clients, use
`stream_asyncio` with `async with` and `async for`. The context yields UTF-8
frames with LF line endings on HTTP 200 and a detailed SDK response on other
statuses. The response closes when you exit the context. Existing `sync` and
`asyncio` calls buffer the stream until EOF.

## Regenerating the client

The committed client is generated from `openapi.json`. To re-derive it:

```bash
make install-generator  # installs the pinned generation toolchain
make generate           # verifies the pin before regenerating
```

Use Python 3.11 or newer for generation. Set `PYTHON` on both commands to select
a specific interpreter. `make generate` requires macOS or Linux and a filesystem that supports atomic
directory exchange (`renamex_np` with `RENAME_SWAP` on macOS or
`renameat2` with `RENAME_EXCHANGE` on Linux).

GitLab CI runs via the external project `ci_config_path`
(`templates/sdk.yml@example-private/busbar-ci:main`), which verifies `openapi.json`
against `.busbar-engine-rev`, runs `make generate` and `make test`, and fails
on any modified or untracked generated files (`git status --porcelain`).

## Client safety and customization

The checked-in `templates/` directory customizes the pinned generator. Keep it
when regenerating: `make generate` applies these templates automatically.
Client builder methods return independent configurations and do not mutate the
original client's transports. Client and response representations omit credentials
and payloads; model representations omit fields because arbitrary API settings
and extension properties may contain secrets. Explicit attributes and `to_dict()`
still expose the requested data. Unexpected-status exceptions retain the raw
response in `.content`, but omit it from their diagnostic text. Nonstandard HTTP
status codes are retained as integers; standard codes remain `HTTPStatus` values.

## Admin API compatibility

The SDK rejects malformed authentication fields, including control characters and
surrounding header whitespace, before handing them to the
HTTP transport, preventing malformed credentials from being echoed in transport
errors. Well-formed credentials retain the same wire format.

The SDK strips `Authorization`, `x-admin-token`, and the configured
`auth_header_name` on cross-origin redirects with SDK-managed clients.
Same-origin redirects retain the credential. Manually supplied HTTPX clients
retain their own authentication and redirect configuration.

Some newer response fields remain optional on decode for compatibility with
older 1.5.x engines, as covered by `tests/test_wire_compatibility.py`.

After `set_httpx_client()` or `set_async_httpx_client()`, configure the supplied
HTTPX client directly. The `with_headers`, `with_cookies`, and `with_timeout`
builders reject this combination because a caller-owned transport cannot safely
be copied; silently dropping it could change the request destination.

SDK endpoint calls limit accumulated decoded response bodies, including redirect
responses, to 32 MiB per call by default.
Set `max_response_bytes` to a positive integer on either client to allow larger
trusted admin responses. Oversized responses raise `ValueError` and close their
streams. HTTPX continues to handle content decoding; this limit bounds SDK
accumulation rather than the decoder's transient allocation.

The schema is the canonical 1.6.0 Admin API snapshot. Existing path-derived
endpoint module imports remain available as compatibility aliases when their
operation is present in the 1.6.0 schema. Use `get_kinds` and
`get_kinds_kind_instances` for discovery. Request models carry the documented JSON bodies, and key
responses expose signed `token` credentials and group metadata. Hook reads expose
`settings_keys`, preserving the server's redacted projection. Models whose schemas
forbid unknown fields reject them in `from_dict()` instead of silently dropping
configuration such as removed key limits. Malformed nullable model objects raise
a parsing error; a genuine JSON `null` remains accepted.

The response budget also applies to SDK calls made through a manually supplied
HTTPX client. Other calls through that HTTPX client keep their existing behavior.

## License

Apache-2.0 © Busbar, Inc.
