from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.rate_history_page import RateHistoryPage
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    *,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(cursor, Unset):
        if not isinstance(cursor, str):
            raise TypeError("query parameter cursor must be a string")
        params["cursor"] = cursor
    if not isinstance(limit, Unset):
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("query parameter limit must be an integer")
        if limit < 1:
            raise ValueError("query parameter limit must be >= 1")
        if limit > 1000:
            raise ValueError("query parameter limit must be <= 1000")
        params["limit"] = limit

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/ledger/rate-history",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RateHistoryPage | None:
    if response.status_code == 200:
        try:
            response_200 = RateHistoryPage.from_dict(_decode_json(response.content))

            return response_200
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
    if response.status_code == 413:
        try:
            response_413 = Error.from_dict(_decode_json(response.content))

            return response_413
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
) -> Response[Error | RateHistoryPage]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | RateHistoryPage]:
    """The dated rate-card history: every entry, its window and its rate card

     One row per entry of the fleet-shared rate-card history, read from the store (never this node's copy
    of it), in key order: the entry's identity, its window in milliseconds since the epoch, the spans in
    which it is the rate card in force, how and by whom it was written, and every rate and fee of its
    rate card as exact decimal text. A rate card prices an instant from its start, inclusive, to its
    end, exclusive. Every node answers the same rows for the same store state; `generation` names the
    state a page was read at. Pages with `cursor` and `limit`. A read: it mutates nothing, is never
    posture-gated, and needs no more authority than `GET /usage`.

    Args:
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | RateHistoryPage]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | RateHistoryPage | None:
    """The dated rate-card history: every entry, its window and its rate card

     One row per entry of the fleet-shared rate-card history, read from the store (never this node's copy
    of it), in key order: the entry's identity, its window in milliseconds since the epoch, the spans in
    which it is the rate card in force, how and by whom it was written, and every rate and fee of its
    rate card as exact decimal text. A rate card prices an instant from its start, inclusive, to its
    end, exclusive. Every node answers the same rows for the same store state; `generation` names the
    state a page was read at. Pages with `cursor` and `limit`. A read: it mutates nothing, is never
    posture-gated, and needs no more authority than `GET /usage`.

    Args:
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | RateHistoryPage
    """

    return sync_detailed(
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | RateHistoryPage]:
    """The dated rate-card history: every entry, its window and its rate card

     One row per entry of the fleet-shared rate-card history, read from the store (never this node's copy
    of it), in key order: the entry's identity, its window in milliseconds since the epoch, the spans in
    which it is the rate card in force, how and by whom it was written, and every rate and fee of its
    rate card as exact decimal text. A rate card prices an instant from its start, inclusive, to its
    end, exclusive. Every node answers the same rows for the same store state; `generation` names the
    state a page was read at. Pages with `cursor` and `limit`. A read: it mutates nothing, is never
    posture-gated, and needs no more authority than `GET /usage`.

    Args:
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | RateHistoryPage]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | RateHistoryPage | None:
    """The dated rate-card history: every entry, its window and its rate card

     One row per entry of the fleet-shared rate-card history, read from the store (never this node's copy
    of it), in key order: the entry's identity, its window in milliseconds since the epoch, the spans in
    which it is the rate card in force, how and by whom it was written, and every rate and fee of its
    rate card as exact decimal text. A rate card prices an instant from its start, inclusive, to its
    end, exclusive. Every node answers the same rows for the same store state; `generation` names the
    state a page was read at. Pages with `cursor` and `limit`. A read: it mutates nothing, is never
    posture-gated, and needs no more authority than `GET /usage`.

    Args:
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | RateHistoryPage
    """

    return (
        await asyncio_detailed(
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
