from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_key_req import CreateKeyReq
from ...models.created_key_view import CreatedKeyView
from ...models.error import Error
from ...types import (
    UNSET,
    Response,
    Unset,
    _build_response_async,
    _decode_json,
    _DeferredJSONBody,
)


def _build_kwargs(
    *,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/keys",
    }

    if _defer_json:
        _kwargs["json"] = _DeferredJSONBody(body)
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _get_kwargs(
    *,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreatedKeyView | Error | None:
    if response.status_code == 201:
        try:
            response_201 = CreatedKeyView.from_dict(_decode_json(response.content))

            return response_201
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            exc.status_code = response.status_code  # type: ignore[attr-defined]
            exc.content = response.content  # type: ignore[attr-defined]
            raise
    if response.status_code == 400:
        try:
            response_400 = Error.from_dict(_decode_json(response.content))

            return response_400
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 401:
        try:
            response_401 = Error.from_dict(_decode_json(response.content))

            return response_401
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 403:
        try:
            response_403 = Error.from_dict(_decode_json(response.content))

            return response_403
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 409:
        try:
            response_409 = Error.from_dict(_decode_json(response.content))

            return response_409
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 413:
        try:
            response_413 = Error.from_dict(_decode_json(response.content))

            return response_413
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 429:
        try:
            response_429 = Error.from_dict(_decode_json(response.content))

            return response_429
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 500:
        try:
            response_500 = Error.from_dict(_decode_json(response.content))

            return response_500
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 503:
        try:
            response_503 = Error.from_dict(_decode_json(response.content))

            return response_503
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    try:
        response_default = Error.from_dict(_decode_json(response.content))

        return response_default
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        # An intermediary may return an undocumented non-JSON or malformed body.
        # Preserve the raw response and the caller's unexpected-status policy.
        if client.raise_on_unexpected_status:
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreatedKeyView | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[CreatedKeyView | Error]:
    """Mint a virtual key. The secret is returned EXACTLY once. Honors an `Idempotency-Key` header (per-
    principal ~10min replay of a settled answer; a retry whose first attempt never settled is refused in
    flight, never minted again; a malformed header is refused, never ignored)

    Args:
        idempotency_key (str | Unset):
        body (CreateKeyReq): `POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed
            expiring token. A minted
            key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rate/budget cap on a
            key: all
            enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the
            removed
            1.4.x fields (per-key budget, rate caps, budget_period) fail loudly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[CreatedKeyView | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> CreatedKeyView | Error | None:
    """Mint a virtual key. The secret is returned EXACTLY once. Honors an `Idempotency-Key` header (per-
    principal ~10min replay of a settled answer; a retry whose first attempt never settled is refused in
    flight, never minted again; a malformed header is refused, never ignored)

    Args:
        idempotency_key (str | Unset):
        body (CreateKeyReq): `POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed
            expiring token. A minted
            key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rate/budget cap on a
            key: all
            enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the
            removed
            1.4.x fields (per-key budget, rate caps, budget_period) fail loudly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        CreatedKeyView | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[CreatedKeyView | Error]:
    """Mint a virtual key. The secret is returned EXACTLY once. Honors an `Idempotency-Key` header (per-
    principal ~10min replay of a settled answer; a retry whose first attempt never settled is refused in
    flight, never minted again; a malformed header is refused, never ignored)

    Args:
        idempotency_key (str | Unset):
        body (CreateKeyReq): `POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed
            expiring token. A minted
            key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rate/budget cap on a
            key: all
            enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the
            removed
            1.4.x fields (per-key budget, rate caps, budget_period) fail loudly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[CreatedKeyView | Error]
    """

    kwargs = _build_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> CreatedKeyView | Error | None:
    """Mint a virtual key. The secret is returned EXACTLY once. Honors an `Idempotency-Key` header (per-
    principal ~10min replay of a settled answer; a retry whose first attempt never settled is refused in
    flight, never minted again; a malformed header is refused, never ignored)

    Args:
        idempotency_key (str | Unset):
        body (CreateKeyReq): `POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed
            expiring token. A minted
            key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rate/budget cap on a
            key: all
            enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the
            removed
            1.4.x fields (per-key budget, rate caps, budget_period) fail loudly.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        CreatedKeyView | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
