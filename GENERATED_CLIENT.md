# busbar-admin
A client library for accessing Busbar Admin API

## Usage
First, create a client:

```python
from busbar_admin import Client

client = Client(base_url="https://api.example.com")
```

If the endpoints you're going to hit require authentication, use `AuthenticatedClient` instead:

```python
from busbar_admin import AuthenticatedClient

client = AuthenticatedClient(base_url="https://api.example.com", token="SuperSecretToken")
```

Now call your endpoint and use your models:

```python
from busbar_admin.models import Error, InfoView
from busbar_admin.api.default import get_api_v1_admin_info
from busbar_admin.types import Response

with client as client:
    my_data: Error | InfoView | None = get_api_v1_admin_info.sync(client=client)
    # or if you need more info (e.g. status_code)
    response: Response[Error | InfoView] = get_api_v1_admin_info.sync_detailed(client=client)
```

Or do the same thing with an async version:

```python
from busbar_admin.models import Error, InfoView
from busbar_admin.api.default import get_api_v1_admin_info
from busbar_admin.types import Response

async with client as client:
    my_data: Error | InfoView | None = await get_api_v1_admin_info.asyncio(client=client)
    response: Response[Error | InfoView] = await get_api_v1_admin_info.asyncio_detailed(client=client)
```

By default, when you're calling an HTTPS API it will attempt to verify that SSL is working correctly. Using certificate verification is highly recommended most of the time, but sometimes you may need to authenticate to a server (especially an internal server) using a custom certificate bundle.

```python
client = AuthenticatedClient(
    base_url="https://internal_api.example.com",
    token="SuperSecretToken",
    verify_ssl="/path/to/certificate_bundle.pem",
)
```

You can also disable certificate validation altogether, but beware that **this is a security risk**.

```python
client = AuthenticatedClient(base_url="https://internal_api.example.com", token="SuperSecretToken", verify_ssl=False)
```

Things to know:
1. Every path/method combo becomes a Python module with four functions:
    1. `sync`: Blocking request that returns `sync_detailed(...).parsed`. This can be a success model, a declared error model such as `Error` (including a matching default response), or `None` when an undeclared or empty response has no parsed result.
    1. `sync_detailed`: Blocking request that returns a `Response` with the status, headers, raw content, and parsed result.
    1. `asyncio`: Asynchronous request that returns `(await asyncio_detailed(...)).parsed` under the same rules as `sync`.
    1. `asyncio_detailed`: Like `sync_detailed` but async instead of blocking

1. All path/query params, and bodies become method arguments.
1. If your endpoint had any tags on it, the first tag will be used as a module name for the function (default above)
1. Any endpoint which did not have a tag will be in `busbar_admin.api.default`

## Advanced customizations

There are more settings on the generated `Client` class which let you control more runtime behavior, check out the docstring on that class for more info. You can also customize the underlying `httpx2.Client` or `httpx2.AsyncClient` (depending on your use-case):

```python
from busbar_admin import Client


def log_request(request):
    print(f"Request event hook: {request.method} {request.url} - Waiting for response")


def log_response(response):
    request = response.request
    print(f"Response event hook: {request.method} {request.url} - Status {response.status_code}")


client = Client(
    base_url="https://api.example.com",
    httpx_args={"event_hooks": {"request": [log_request], "response": [log_response]}},
)

# Or get the underlying httpx client to modify directly with client.get_httpx_client() or client.get_async_httpx_client()
```

Note: For buffered SDK calls, the SDK enforces `max_response_bytes` inside its transport wrapper before response hooks run so oversized responses never reach user hooks. Inside `event_hooks["response"]`, inspect the decoded body via `response.content`, `response.read()` / `await response.aread()`, or `response.iter_bytes()` / `response.aiter_bytes()` (the raw unbuffered stream `iter_raw()` / `aiter_raw()` is already consumed).

You can even set the httpx client directly, but beware that this will override any existing settings (e.g., base_url):

```python
import httpx2
from busbar_admin import Client

client = Client(
    base_url="https://api.example.com",
)
# Note that base_url needs to be re-set, as would any shared cookies, headers, etc.
client.set_httpx_client(
    httpx2.Client(base_url="https://api.example.com", transport=httpx2.HTTPTransport(proxy="http://localhost:8030"))
)
```

