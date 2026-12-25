# busbar-python

`busbar-admin` is a typed Python client for the Busbar 1.6.0 Admin API (`/api/v1/admin`). It is a standalone SDK that talks to a running Busbar server over HTTP. It is not linked into the default Busbar 1.6.0 distribution and is not a Busbar plugin.

| | |
|---|---|
| **Kind** | SDK (Admin API client) |
| **PyPI package** | `busbar-admin` |
| **Import** | `busbar_admin` |
| **SDK version** | `0.5.0` (unreleased) |
| **Busbar** | Engine 1.6.0 (revision `9e99db22`) |
| **Python** | `>=3.10, <4` |
| **License** | `Apache-2.0` |

[Busbar](https://github.com/GetBusbar/busbar) · [Plugin Guide](https://github.com/GetBusbar/busbar/blob/main/docs/plugins.md) · [Security Policy](SECURITY.md)

> **PyPI package name:** `busbar-admin`. The name `busbar` is already taken on PyPI, so the admin SDK ships as `busbar-admin`.

## Overview

- **Generated client:** The client is generated from the typed OpenAPI 3.1 schema in [`openapi.json`](openapi.json) using [`openapi-python-client`](https://github.com/openapi-generators/openapi-python-client). It includes typed response models such as `InfoView` and `UsageView`. See [GENERATED_CLIENT.md](GENERATED_CLIENT.md).
- **Sync and async:** Each endpoint module provides `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed`.
- **Live SSE streams:** Streaming endpoints such as `get_audit_stream` and `get_records_stream` provide `stream_sync` and `stream_asyncio` context managers.
- **Bearer authentication:** `AuthenticatedClient` sends `Authorization: Bearer <token>`.
- **Redaction guarantees:**
  - The text representations of clients, responses and models leave out credentials, payloads and fields.
  - Unexpected-status exceptions leave the raw body out of their diagnostic text.
  - Explicit attributes, `to_dict()` and an exception's `.content` still return the full data, which may include secrets.
- **Redirect guarantees:** On cross-origin redirects, SDK-managed clients remove `Authorization`, `x-admin-token` and the configured `auth_header_name`. HTTPX clients you supply yourself keep their own authentication and redirect settings.
- **Bounded responses:** Each SDK call stops reading after 64 MiB of decoded response body by default, and redirect responses count toward this limit. Once an SSE stream (`stream_sync`/`stream_asyncio`) starts on HTTP 200, `max_response_bytes` limits each frame rather than the stream's cumulative total.

## Versioning

The SDK version in this branch is **`0.5.0` (unreleased)**. It is versioned separately from the Engine OpenAPI `info.version`. Each SDK release targets one published `/api/v1/admin` schema. This unreleased version targets Busbar 1.6.0 (engine revision `9e99db22`).

## Install

> **Unreleased (`0.5.0`):** PyPI currently serves `0.4.0`. Until `0.5.0` is published, `pip install busbar-admin` installs `0.4.0`; to use the `0.5.0` client documented here, install from this repository instead.

```bash
# Install the unreleased 0.5.0 client from this repository:
pip install "git+https://github.com/GetBusbar/busbar-python.git"

# Once 0.5.0 is published on PyPI:
pip install "busbar-admin>=0.5.0"
```

## Usage

Authenticate to the Admin API with an `Authorization: Bearer` header. `AuthenticatedClient` sends this header when you pass it your token.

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

`http://localhost:8081` is a local plaintext development endpoint. In production, use an `https://` base URL so the admin token is sent over TLS.

The same calls are available in async form: `get_api_v1_admin_info.asyncio` and `.asyncio_detailed`.

### Streaming (SSE)

To iterate over live SSE frames, use `get_audit_stream.stream_sync` or `get_records_stream.stream_sync` as a context manager. With async clients, use `stream_asyncio` with `async with` and `async for`.

- On HTTP 200, the context yields UTF-8 frames with LF line endings. Once streaming starts on HTTP 200, `max_response_bytes` applies per frame rather than to the total stream length.
- On any other status, it yields a detailed SDK response.
- The response closes when you exit the context.

The existing `sync` and `asyncio` calls read the whole stream into memory and return when it ends.

## Client safety and customization

- **Concurrent requests** can share a client once its context has finished entering. Starting a request during entry or entering a client with active requests raises `RuntimeError`. If you install a replacement that shares a custom transport, close the replacement when finished so the transport receives all outstanding context exits.
- **Builder methods:** Client builder methods return independent configurations. They do not change the original client's transports.
- **Representations:** Client and response representations leave out credentials and payloads. Model representations leave out fields, because API settings and extension properties can contain secrets. Explicit attributes and `to_dict()` still return the data you ask for.
- **Unexpected-status exceptions:** These keep the raw response in `.content` but leave it out of their diagnostic text.
- **2xx/3xx decode errors:** If a documented 2xx/3xx response body fails strict decoding (for example, an unexpected extra field on a committed key mint or rotate), the SDK keeps the raised `ValueError`/`KeyError`/`TypeError` out of its message text while attaching `status_code` and `content` attributes on the exception so callers can inspect or recover the raw response bytes.
- **Status codes:** Nonstandard HTTP status codes are kept as integers. Standard codes stay `HTTPStatus` values.
- **Caller-supplied HTTPX clients:** After `set_httpx_client()` or `set_async_httpx_client()`, configure that HTTPX client directly. The `with_headers`, `with_cookies` and `with_timeout` builders refuse this combination: the SDK cannot safely copy a transport you own, and silently dropping it could change where requests go. Exiting a client context closes the installed HTTPX client; later calls then raise `RuntimeError` instead of building a default client, until you install another with `set_httpx_client()` or `set_async_httpx_client()`.
- **Timeouts:** SSE and streamed calls (`stream_sync`/`stream_asyncio`, and `sync`/`asyncio` on the SSE endpoints) raise the configured read timeout to at least 90 seconds. Long polls that pass `wait` raise it to at least min(wait, 30) + 15 seconds. Other timeouts apply as configured.
- **Response size limit:** SDK endpoint calls stop reading after 64 MiB of decoded response body per call by default, and redirect responses count toward the limit. Once SSE streaming (`stream_sync`/`stream_asyncio`) starts on HTTP 200, `max_response_bytes` limits each frame rather than the stream's cumulative total. To allow larger trusted admin responses, set `max_response_bytes` to a positive integer on either client. An oversized response raises `ValueError` and its stream is closed. HTTPX still does the content decoding, so the limit caps what the SDK collects, not the decoder's temporary memory use. The limit also covers SDK calls made through an HTTPX client you supply. Other calls through that client behave as before.

## Admin API compatibility

### Credential validation

The SDK rejects malformed authentication values, including control characters and leading or trailing whitespace in headers, before they reach the HTTP transport. This covers the token, prefix and `auth_header_name` of `AuthenticatedClient`, and any `Authorization` or `x-admin-token` header supplied through `headers=` or `with_headers()` on either client. This keeps malformed credentials out of transport error messages. Well-formed credentials go over the wire in the same format as before.

### Redirects

On cross-origin redirects, SDK-managed clients remove `Authorization`, `x-admin-token` and the configured `auth_header_name`. Same-origin redirects keep the credential. HTTPX clients you supply yourself keep their own authentication and redirect settings.

### Schema

The schema is the canonical Busbar 1.6.0 Admin API snapshot.

- **Endpoint modules:** Older endpoint module imports named after API paths still work as aliases, as long as their operation exists in the 1.6.0 schema.
- **Discovery:** Use `get_kinds` and `get_kinds_kind_instances`.
- **Request models:** These hold the documented JSON bodies.
- **Key responses:** These include signed `token` credentials and group metadata.
- **Hook reads:** These include `settings_keys`, keeping the server's redacted view.
- **Unknown fields:** If a model's schema forbids unknown fields, `from_dict()` rejects them rather than silently dropping configuration such as removed key limits.
- **Null handling:** A malformed nullable model object raises a parsing error. A real JSON `null` is still accepted.

### Incremental 1.6.0 wire compatibility

This SDK targets Busbar 1.6.0 Admin API responses (not 1.5.x). Selected transitional 1.6.0 response fields remain optional on decode (`UNSET` when omitted by earlier 1.6.0 builds); `tests/test_wire_compatibility.py` covers this behavior.

## Regenerating and testing the client

The committed client is generated from `openapi.json`. To regenerate it:

```bash
make install-generator  # installs the pinned generation toolchain
make generate           # checks the pinned toolchain, then regenerates
make test               # runs the test suite
```

Requirements:

- **Python:** 3.11 or newer for generation. To use a specific interpreter, set `PYTHON` on both commands.
- **Platform:** `make generate` needs macOS or Linux.
- **Filesystem:** The filesystem must support atomic directory exchange: `renamex_np` with `RENAME_SWAP` on macOS, or `renameat2` with `RENAME_EXCHANGE` on Linux.

The checked-in `templates/` directory customizes the pinned generator. Keep it when you regenerate; `make generate` applies it automatically.

### Automated checks

The repository's automated checks:

1. Compare `openapi.json` with the engine revision in `.busbar-engine-rev`.
2. Run `make generate`, then `make test`.
3. Run `git status --porcelain`.

A check fails if:

- `openapi.json` does not match the pinned engine revision.
- Generation or tests fail.
- Regeneration modifies tracked generated files or creates untracked ones.

## Security

To report a vulnerability, see [SECURITY.md](SECURITY.md).

## License

Apache-2.0. See [LICENSE](LICENSE).
