from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset, _decode_json


def _get_kwargs(
    kind: str,
    name: str,
    *,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(kind, str):
        raise TypeError("path parameter kind must be a string")
    if kind == "":
        raise ValueError("path parameter kind must not be empty")
    _path_kind = str.__str__(kind)
    if not isinstance(name, str):
        raise TypeError("path parameter name must be a string")
    if name == "":
        raise ValueError("path parameter name must not be empty")
    _path_name = str.__str__(name)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/plugins/{kind}/{name}/reopen".format(
            kind=quote(_path_kind, safe="").replace(".", "%2E"),
            name=quote(_path_name, safe="").replace(".", "%2E"),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204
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
    if response.status_code == 404:
        try:
            response_404 = Error.from_dict(_decode_json(response.content))

            return response_404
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    kind: str,
    name: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Reopen an open plugin instance now (skip the rest of its cooldown)

     Addressed by the kind's manifest word (`auth`, `store`, `secret`, `hook`, `export`, `plane`,
    `transport`) and the configured instance name. An OPEN instance (its breaker cooling down after a
    hang or faults in a row) serves again at once: its breaker closes with its counts kept, and one
    `plugin.health` row (`reopened`, cause `operator`) is written beside this verb's own `plugin.reopen`
    row, which names the admin principal. A STOPPED instance (integrity evidence) is never reopened in
    place: 409, and only a restart or a reload that opens it again from a verified image clears it. The
    request body is not read. With `Idempotency-Key`, a retry is answered the first answer and reopens
    nothing again.

    Args:
        kind (str):
        name (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        name=name,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    kind: str,
    name: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | None:
    """Reopen an open plugin instance now (skip the rest of its cooldown)

     Addressed by the kind's manifest word (`auth`, `store`, `secret`, `hook`, `export`, `plane`,
    `transport`) and the configured instance name. An OPEN instance (its breaker cooling down after a
    hang or faults in a row) serves again at once: its breaker closes with its counts kept, and one
    `plugin.health` row (`reopened`, cause `operator`) is written beside this verb's own `plugin.reopen`
    row, which names the admin principal. A STOPPED instance (integrity evidence) is never reopened in
    place: 409, and only a restart or a reload that opens it again from a verified image clears it. The
    request body is not read. With `Idempotency-Key`, a retry is answered the first answer and reopens
    nothing again.

    Args:
        kind (str):
        name (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return sync_detailed(
        kind=kind,
        name=name,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    kind: str,
    name: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Reopen an open plugin instance now (skip the rest of its cooldown)

     Addressed by the kind's manifest word (`auth`, `store`, `secret`, `hook`, `export`, `plane`,
    `transport`) and the configured instance name. An OPEN instance (its breaker cooling down after a
    hang or faults in a row) serves again at once: its breaker closes with its counts kept, and one
    `plugin.health` row (`reopened`, cause `operator`) is written beside this verb's own `plugin.reopen`
    row, which names the admin principal. A STOPPED instance (integrity evidence) is never reopened in
    place: 409, and only a restart or a reload that opens it again from a verified image clears it. The
    request body is not read. With `Idempotency-Key`, a retry is answered the first answer and reopens
    nothing again.

    Args:
        kind (str):
        name (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        name=name,
        idempotency_key=idempotency_key,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    kind: str,
    name: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | None:
    """Reopen an open plugin instance now (skip the rest of its cooldown)

     Addressed by the kind's manifest word (`auth`, `store`, `secret`, `hook`, `export`, `plane`,
    `transport`) and the configured instance name. An OPEN instance (its breaker cooling down after a
    hang or faults in a row) serves again at once: its breaker closes with its counts kept, and one
    `plugin.health` row (`reopened`, cause `operator`) is written beside this verb's own `plugin.reopen`
    row, which names the admin principal. A STOPPED instance (integrity evidence) is never reopened in
    place: 409, and only a restart or a reload that opens it again from a verified image clears it. The
    request body is not read. With `Idempotency-Key`, a retry is answered the first answer and reopens
    nothing again.

    Args:
        kind (str):
        name (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            kind=kind,
            name=name,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
