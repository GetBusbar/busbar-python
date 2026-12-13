import ssl
from _thread import LockType
from collections.abc import AsyncGenerator, Generator
from threading import Lock
from typing import Any, Self

import httpx2
from attrs import define, evolve, field

_DEFAULT_MAX_RESPONSE_BYTES = 32 * 1024 * 1024


def _validate_response_limit(instance: Any, attribute: Any, value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise ValueError("max_response_bytes must be a positive integer")


@define
class _ResponseBudget:
    remaining: int
    active: bool = True


_RESPONSE_BUDGET = "busbar.response_budget"
_RESPONSE_COUNTED = "busbar.response_counted"


class _BudgetAuth(httpx2.Auth):
    def __init__(self, delegate: httpx2.Auth | None, budget: _ResponseBudget) -> None:
        self.delegate = delegate
        self.budget = budget

    def _auth(self, request: httpx2.Request) -> httpx2.Auth:
        if self.delegate is not None:
            return self.delegate
        url = request.url
        return httpx2.BasicAuth(url.username, url.password)

    def sync_auth_flow(self, request: httpx2.Request) -> Generator[httpx2.Request, httpx2.Response, None]:
        if self.delegate is None and not (request.url.username or request.url.password):
            # No auth to run: the base `httpx2.Auth` flow sends the request once and ends.
            request.extensions[_RESPONSE_BUDGET] = self.budget
            yield request
            return
        flow = self._auth(request).sync_auth_flow(request)
        try:
            request = next(flow)
            while True:
                request.extensions[_RESPONSE_BUDGET] = self.budget
                response = yield request
                try:
                    request = flow.send(response)
                except StopIteration:
                    return
        finally:
            flow.close()

    async def async_auth_flow(self, request: httpx2.Request) -> AsyncGenerator[httpx2.Request, httpx2.Response]:
        if self.delegate is None and not (request.url.username or request.url.password):
            request.extensions[_RESPONSE_BUDGET] = self.budget
            yield request
            return
        flow = self._auth(request).async_auth_flow(request)
        try:
            request = await anext(flow)
            while True:
                request.extensions[_RESPONSE_BUDGET] = self.budget
                response = yield request
                try:
                    request = await flow.asend(response)
                except StopAsyncIteration:
                    return
        finally:
            await flow.aclose()


def _response_budget(response: httpx2.Response) -> _ResponseBudget | None:
    budget = response.request.extensions.get(_RESPONSE_BUDGET)
    if budget is None or not budget.active or response.extensions.get(_RESPONSE_COUNTED) is budget:
        return None
    return budget


def _consume_response_bytes(budget: _ResponseBudget, size: int) -> None:
    if size > budget.remaining:
        raise ValueError("Admin response exceeds configured size limit")
    budget.remaining -= size


def _limit_response(response: httpx2.Response) -> None:
    budget = _response_budget(response)
    if budget is None:
        return
    if response.is_stream_consumed:
        _consume_response_bytes(budget, len(response.content))
    else:
        # Decoded chunks are kept as-is and joined once: a single-chunk body is cached without a
        # copy (bytes.join returns its only item), larger ones are copied exactly once.
        chunks: list[bytes] = []
        for chunk in response.iter_bytes():
            _consume_response_bytes(budget, len(chunk))
            chunks.append(chunk)
        # Populate HTTPX's read cache after bounded decoding, before its redirect/auth readers run.
        response._content = b"".join(chunks)
    response.extensions[_RESPONSE_COUNTED] = budget


async def _limit_async_response(response: httpx2.Response) -> None:
    budget = _response_budget(response)
    if budget is None:
        return
    if response.is_stream_consumed:
        _consume_response_bytes(budget, len(response.content))
    else:
        chunks: list[bytes] = []
        async for chunk in response.aiter_bytes():
            _consume_response_bytes(budget, len(chunk))
            chunks.append(chunk)
        # Match the sync reader without decoding compressed content a second time.
        response._content = b"".join(chunks)
    response.extensions[_RESPONSE_COUNTED] = budget


def _response_hooks(hooks: dict[str, Any], *, asynchronous: bool) -> dict[str, Any]:
    result = dict(hooks)
    guard = _limit_async_response if asynchronous else _limit_response
    result["response"] = [guard, *(hook for hook in result.get("response", ()) if hook is not guard)]
    return result


@define
class Client:
    """A class for keeping track of data related to the API

    The following are accepted as keyword arguments and will be used to construct httpx Clients internally:

        ``base_url``: The base URL for the API, all requests are made to a relative path to this URL

        ``cookies``: A dictionary of cookies to be sent with every request

        ``headers``: A dictionary of headers to be sent with every request

        ``timeout``: The maximum amount of a time a request can take. API functions will raise
        httpx2.TimeoutException if this is exceeded.

        ``verify_ssl``: Whether or not to verify the SSL certificate of the API server. This should be True in production,
        but can be set to False for testing purposes.

        ``follow_redirects``: Whether or not to follow redirects. Default value is False.

        ``httpx_args``: A dictionary of additional arguments to be passed to the ``httpx2.Client`` and ``httpx2.AsyncClient`` constructor.


    Attributes:
        max_response_bytes: Maximum accumulated decoded response bytes per SDK call, including redirects (32 MiB by default).
        raise_on_unexpected_status: Whether or not to raise an errors.UnexpectedStatus if the API returns a
            status code that was not documented in the source OpenAPI document. Can also be provided as a keyword
            argument to the constructor.
    """

    raise_on_unexpected_status: bool = field(default=False, kw_only=True)
    max_response_bytes: int = field(
        default=_DEFAULT_MAX_RESPONSE_BYTES, kw_only=True, validator=_validate_response_limit
    )
    _base_url: str = field(alias="base_url", repr=False)
    _cookies: dict[str, str] = field(factory=dict, kw_only=True, alias="cookies", repr=False, converter=dict)
    _headers: dict[str, str] = field(factory=dict, kw_only=True, alias="headers", repr=False, converter=dict)
    _timeout: httpx2.Timeout | None = field(default=None, kw_only=True, alias="timeout")
    _verify_ssl: str | bool | ssl.SSLContext = field(default=True, kw_only=True, alias="verify_ssl")
    _follow_redirects: bool = field(default=False, kw_only=True, alias="follow_redirects")
    _httpx_args: dict[str, Any] = field(factory=dict, kw_only=True, alias="httpx_args", repr=False, converter=dict)
    _client: httpx2.Client | None = field(default=None, init=False)
    _async_client: httpx2.AsyncClient | None = field(default=None, init=False)
    _has_manual_client: bool = field(default=False, init=False, repr=False)
    _client_lock: LockType = field(factory=Lock, init=False, repr=False, eq=False)
    _context_client: httpx2.Client | None = field(default=None, init=False, repr=False, eq=False)
    _async_context_client: httpx2.AsyncClient | None = field(default=None, init=False, repr=False, eq=False)

    def _request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        budget = _ResponseBudget(self.max_response_bytes)
        client = self.get_httpx_client()
        try:
            with client.stream(auth=_BudgetAuth(client.auth, budget), **request_kwargs) as response:
                _limit_response(response)
                return response
        finally:
            budget.active = False

    async def _async_request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        budget = _ResponseBudget(self.max_response_bytes)
        client = self.get_async_httpx_client()
        try:
            async with client.stream(auth=_BudgetAuth(client.auth, budget), **request_kwargs) as response:
                await _limit_async_response(response)
                return response
        finally:
            budget.active = False

    def _get_headers(self) -> dict[str, str]:
        return dict(self._headers)

    def _get_httpx_args(self, *, asynchronous: bool = False) -> dict[str, Any]:
        args = dict(self._httpx_args)
        args["event_hooks"] = _response_hooks(args.get("event_hooks") or {}, asynchronous=asynchronous)
        return args

    def _ensure_copyable(self) -> None:
        if self._has_manual_client:
            raise ValueError("Cannot copy a manually supplied HTTPX client; configure that client directly")

    def with_headers(self, headers: dict[str, str]) -> "Client":
        """Get a new client matching this one with additional headers"""
        self._ensure_copyable()
        return evolve(self, headers={**self._headers, **headers})

    def with_cookies(self, cookies: dict[str, str]) -> "Client":
        """Get a new client matching this one with additional cookies"""
        self._ensure_copyable()
        return evolve(self, cookies={**self._cookies, **cookies})

    def with_timeout(self, timeout: httpx2.Timeout) -> "Client":
        """Get a new client matching this one with a new timeout configuration"""
        self._ensure_copyable()
        return evolve(self, timeout=timeout)

    def set_httpx_client(self, client: httpx2.Client) -> Self:
        """Manually set the underlying httpx2.Client

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._client_lock:
            client.event_hooks = _response_hooks(client.event_hooks, asynchronous=False)
            self._client = client
            self._has_manual_client = True
        return self

    def get_httpx_client(self) -> httpx2.Client:
        """Get the underlying httpx2.Client, constructing a new one if not previously set"""
        with self._client_lock:
            if self._client is None:
                self._client = httpx2.Client(
                    base_url=self._base_url,
                    cookies=self._cookies,
                    headers=self._get_headers(),
                    timeout=self._timeout,
                    verify=self._verify_ssl,
                    follow_redirects=self._follow_redirects,
                    **self._get_httpx_args(),
                )
            return self._client

    def __enter__(self) -> Self:
        """Enter a context manager for self.client—you cannot enter twice (see httpx docs)"""
        client = self.get_httpx_client()
        with self._client_lock:
            if self._context_client is not None:
                raise RuntimeError("Cannot enter the client context twice")
            self._context_client = client
        try:
            client.__enter__()
        except BaseException:
            with self._client_lock:
                self._context_client = None
            raise
        return self

    def __exit__(self, *args: Any, **kwargs: Any) -> None:
        """Exit a context manager for internal httpx2.Client (see httpx docs)"""
        with self._client_lock:
            client = self._context_client
        if client is None:
            raise RuntimeError("Cannot exit a client context that has not been entered")
        try:
            client.__exit__(*args, **kwargs)
        finally:
            with self._client_lock:
                self._context_client = None

    def set_async_httpx_client(self, async_client: httpx2.AsyncClient) -> Self:
        """Manually set the underlying httpx2.AsyncClient

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._client_lock:
            async_client.event_hooks = _response_hooks(async_client.event_hooks, asynchronous=True)
            self._async_client = async_client
            self._has_manual_client = True
        return self

    def get_async_httpx_client(self) -> httpx2.AsyncClient:
        """Get the underlying httpx2.AsyncClient, constructing a new one if not previously set"""
        with self._client_lock:
            if self._async_client is None:
                self._async_client = httpx2.AsyncClient(
                    base_url=self._base_url,
                    cookies=self._cookies,
                    headers=self._get_headers(),
                    timeout=self._timeout,
                    verify=self._verify_ssl,
                    follow_redirects=self._follow_redirects,
                    **self._get_httpx_args(asynchronous=True),
                )
            return self._async_client

    async def __aenter__(self) -> Self:
        """Enter a context manager for underlying httpx2.AsyncClient—you cannot enter twice (see httpx docs)"""
        client = self.get_async_httpx_client()
        with self._client_lock:
            if self._async_context_client is not None:
                raise RuntimeError("Cannot enter the async client context twice")
            self._async_context_client = client
        try:
            await client.__aenter__()
        except BaseException:
            with self._client_lock:
                self._async_context_client = None
            raise
        return self

    async def __aexit__(self, *args: Any, **kwargs: Any) -> None:
        """Exit a context manager for underlying httpx2.AsyncClient (see httpx docs)"""
        with self._client_lock:
            client = self._async_context_client
        if client is None:
            raise RuntimeError("Cannot exit an async client context that has not been entered")
        try:
            await client.__aexit__(*args, **kwargs)
        finally:
            with self._client_lock:
                self._async_context_client = None


@define
class AuthenticatedClient:
    """A Client which has been authenticated for use on secured endpoints

    The following are accepted as keyword arguments and will be used to construct httpx Clients internally:

        ``base_url``: The base URL for the API, all requests are made to a relative path to this URL

        ``cookies``: A dictionary of cookies to be sent with every request

        ``headers``: A dictionary of headers to be sent with every request

        ``timeout``: The maximum amount of a time a request can take. API functions will raise
        httpx2.TimeoutException if this is exceeded.

        ``verify_ssl``: Whether or not to verify the SSL certificate of the API server. This should be True in production,
        but can be set to False for testing purposes.

        ``follow_redirects``: Whether or not to follow redirects. Default value is False.

        ``httpx_args``: A dictionary of additional arguments to be passed to the ``httpx2.Client`` and ``httpx2.AsyncClient`` constructor.


    Attributes:
        max_response_bytes: Maximum accumulated decoded response bytes per SDK call, including redirects (32 MiB by default).
        raise_on_unexpected_status: Whether or not to raise an errors.UnexpectedStatus if the API returns a
            status code that was not documented in the source OpenAPI document. Can also be provided as a keyword
            argument to the constructor.
        token: The token to use for authentication
        prefix: The prefix to use for the Authorization header
        auth_header_name: The name of the Authorization header
    """

    raise_on_unexpected_status: bool = field(default=False, kw_only=True)
    max_response_bytes: int = field(
        default=_DEFAULT_MAX_RESPONSE_BYTES, kw_only=True, validator=_validate_response_limit
    )
    _base_url: str = field(alias="base_url", repr=False)
    _cookies: dict[str, str] = field(factory=dict, kw_only=True, alias="cookies", repr=False, converter=dict)
    _headers: dict[str, str] = field(factory=dict, kw_only=True, alias="headers", repr=False, converter=dict)
    _timeout: httpx2.Timeout | None = field(default=None, kw_only=True, alias="timeout")
    _verify_ssl: str | bool | ssl.SSLContext = field(default=True, kw_only=True, alias="verify_ssl")
    _follow_redirects: bool = field(default=False, kw_only=True, alias="follow_redirects")
    _httpx_args: dict[str, Any] = field(factory=dict, kw_only=True, alias="httpx_args", repr=False, converter=dict)
    _client: httpx2.Client | None = field(default=None, init=False)
    _async_client: httpx2.AsyncClient | None = field(default=None, init=False)
    _has_manual_client: bool = field(default=False, init=False, repr=False)
    _client_lock: LockType = field(factory=Lock, init=False, repr=False, eq=False)
    _context_client: httpx2.Client | None = field(default=None, init=False, repr=False, eq=False)
    _async_context_client: httpx2.AsyncClient | None = field(default=None, init=False, repr=False, eq=False)

    token: str = field(repr=False)
    prefix: str = "Bearer"
    auth_header_name: str = "Authorization"

    def _request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        budget = _ResponseBudget(self.max_response_bytes)
        client = self.get_httpx_client()
        try:
            with client.stream(auth=_BudgetAuth(client.auth, budget), **request_kwargs) as response:
                _limit_response(response)
                return response
        finally:
            budget.active = False

    async def _async_request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        budget = _ResponseBudget(self.max_response_bytes)
        client = self.get_async_httpx_client()
        try:
            async with client.stream(auth=_BudgetAuth(client.auth, budget), **request_kwargs) as response:
                await _limit_async_response(response)
                return response
        finally:
            budget.active = False

    def _get_headers(self) -> dict[str, str]:
        for value in (self.token, self.prefix, self.auth_header_name):
            if not isinstance(value, str) or any(not 0x20 <= ord(char) <= 0x7E for char in value):
                raise ValueError("Authentication fields must contain printable ASCII characters")
        header_name = self.auth_header_name.lower()
        if not header_name or any(not (c.isalnum() or c in "!#$%&'*+-.^_`|~") for c in header_name):
            raise ValueError("Authentication header name must be a valid HTTP token")
        if not self.token or " " in self.token or " " in self.prefix:
            raise ValueError("Authentication token and prefix must not be empty or contain whitespace")
        headers = {key: value for key, value in self._headers.items() if key.lower() != header_name}
        value = f"{self.prefix} {self.token}" if self.prefix else self.token
        if value != value.strip(" "):
            raise ValueError("Authentication header must not have surrounding whitespace")
        headers[self.auth_header_name] = value
        return headers

    def _get_httpx_args(self, *, asynchronous: bool = False) -> dict[str, Any]:
        args = dict(self._httpx_args)
        base = httpx2.URL(self._base_url)
        origin = (base.scheme, base.host, base.port)
        header_name = self.auth_header_name

        def guard(request: httpx2.Request) -> None:
            url = request.url
            if (url.scheme, url.host, url.port) != origin:
                request.headers.pop(header_name, None)

        async def async_guard(request: httpx2.Request) -> None:
            guard(request)

        hooks = dict(args.get("event_hooks") or {})
        hooks["request"] = [async_guard if asynchronous else guard, *hooks.get("request", [])]
        args["event_hooks"] = hooks
        args["event_hooks"] = _response_hooks(args.get("event_hooks") or {}, asynchronous=asynchronous)
        return args

    def _ensure_copyable(self) -> None:
        if self._has_manual_client:
            raise ValueError("Cannot copy a manually supplied HTTPX client; configure that client directly")

    def with_headers(self, headers: dict[str, str]) -> "AuthenticatedClient":
        """Get a new client matching this one with additional headers"""
        self._ensure_copyable()
        return evolve(self, headers={**self._headers, **headers})

    def with_cookies(self, cookies: dict[str, str]) -> "AuthenticatedClient":
        """Get a new client matching this one with additional cookies"""
        self._ensure_copyable()
        return evolve(self, cookies={**self._cookies, **cookies})

    def with_timeout(self, timeout: httpx2.Timeout) -> "AuthenticatedClient":
        """Get a new client matching this one with a new timeout configuration"""
        self._ensure_copyable()
        return evolve(self, timeout=timeout)

    def set_httpx_client(self, client: httpx2.Client) -> Self:
        """Manually set the underlying httpx2.Client

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._client_lock:
            client.event_hooks = _response_hooks(client.event_hooks, asynchronous=False)
            self._client = client
            self._has_manual_client = True
        return self

    def get_httpx_client(self) -> httpx2.Client:
        """Get the underlying httpx2.Client, constructing a new one if not previously set"""
        with self._client_lock:
            if self._client is None:
                self._client = httpx2.Client(
                    base_url=self._base_url,
                    cookies=self._cookies,
                    headers=self._get_headers(),
                    timeout=self._timeout,
                    verify=self._verify_ssl,
                    follow_redirects=self._follow_redirects,
                    **self._get_httpx_args(),
                )
            return self._client

    def __enter__(self) -> Self:
        """Enter a context manager for self.client—you cannot enter twice (see httpx docs)"""
        client = self.get_httpx_client()
        with self._client_lock:
            if self._context_client is not None:
                raise RuntimeError("Cannot enter the client context twice")
            self._context_client = client
        try:
            client.__enter__()
        except BaseException:
            with self._client_lock:
                self._context_client = None
            raise
        return self

    def __exit__(self, *args: Any, **kwargs: Any) -> None:
        """Exit a context manager for internal httpx2.Client (see httpx docs)"""
        with self._client_lock:
            client = self._context_client
        if client is None:
            raise RuntimeError("Cannot exit a client context that has not been entered")
        try:
            client.__exit__(*args, **kwargs)
        finally:
            with self._client_lock:
                self._context_client = None

    def set_async_httpx_client(self, async_client: httpx2.AsyncClient) -> Self:
        """Manually set the underlying httpx2.AsyncClient

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._client_lock:
            async_client.event_hooks = _response_hooks(async_client.event_hooks, asynchronous=True)
            self._async_client = async_client
            self._has_manual_client = True
        return self

    def get_async_httpx_client(self) -> httpx2.AsyncClient:
        """Get the underlying httpx2.AsyncClient, constructing a new one if not previously set"""
        with self._client_lock:
            if self._async_client is None:
                self._async_client = httpx2.AsyncClient(
                    base_url=self._base_url,
                    cookies=self._cookies,
                    headers=self._get_headers(),
                    timeout=self._timeout,
                    verify=self._verify_ssl,
                    follow_redirects=self._follow_redirects,
                    **self._get_httpx_args(asynchronous=True),
                )
            return self._async_client

    async def __aenter__(self) -> Self:
        """Enter a context manager for underlying httpx2.AsyncClient—you cannot enter twice (see httpx docs)"""
        client = self.get_async_httpx_client()
        with self._client_lock:
            if self._async_context_client is not None:
                raise RuntimeError("Cannot enter the async client context twice")
            self._async_context_client = client
        try:
            await client.__aenter__()
        except BaseException:
            with self._client_lock:
                self._async_context_client = None
            raise
        return self

    async def __aexit__(self, *args: Any, **kwargs: Any) -> None:
        """Exit a context manager for underlying httpx2.AsyncClient (see httpx docs)"""
        with self._client_lock:
            client = self._async_context_client
        if client is None:
            raise RuntimeError("Cannot exit an async client context that has not been entered")
        try:
            await client.__aexit__(*args, **kwargs)
        finally:
            with self._client_lock:
                self._async_context_client = None
