from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_page_view import KeyPageView
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    *,
    enabled: str | Unset = UNSET,
    prefix: str | Unset = UNSET,
    group: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    include: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(enabled, Unset):
        if not isinstance(enabled, str):
            raise TypeError("query parameter enabled must be a string")
        params["enabled"] = enabled
    if not isinstance(prefix, Unset):
        if not isinstance(prefix, str):
            raise TypeError("query parameter prefix must be a string")
        params["prefix"] = prefix
    if not isinstance(group, Unset):
        if not isinstance(group, str):
            raise TypeError("query parameter group must be a string")
        params["group"] = group
    if not isinstance(limit, Unset):
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("query parameter limit must be an integer")
        if limit < 1:
            raise ValueError("query parameter limit must be >= 1")
        if limit > 1000:
            raise ValueError("query parameter limit must be <= 1000")
        params["limit"] = limit
    if not isinstance(cursor, Unset):
        if not isinstance(cursor, str):
            raise TypeError("query parameter cursor must be a string")
        params["cursor"] = cursor
    if not isinstance(include, Unset):
        if not isinstance(include, str):
            raise TypeError("query parameter include must be a string")
        params["include"] = include

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/keys",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | KeyPageView | None:
    if response.status_code == 200:
        try:
            response_200 = KeyPageView.from_dict(_decode_json(response.content))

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
    if response.status_code == 403:
        try:
            response_403 = Error.from_dict(_decode_json(response.content))

            return response_403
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
) -> Response[Error | KeyPageView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    enabled: str | Unset = UNSET,
    prefix: str | Unset = UNSET,
    group: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    include: str | Unset = UNSET,
) -> Response[Error | KeyPageView]:
    """List virtual keys (metadata only; never secrets). Filters: ?enabled=, ?prefix=, ?group= (keys bound
    to a group; a `user:<sub>` leaf's keys are one person's). Paginate: ?limit=, ?cursor= (opaque)

    Args:
        enabled (str | Unset):
        prefix (str | Unset):
        group (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        include (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | KeyPageView]
    """

    kwargs = _get_kwargs(
        enabled=enabled,
        prefix=prefix,
        group=group,
        limit=limit,
        cursor=cursor,
        include=include,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    enabled: str | Unset = UNSET,
    prefix: str | Unset = UNSET,
    group: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    include: str | Unset = UNSET,
) -> Error | KeyPageView | None:
    """List virtual keys (metadata only; never secrets). Filters: ?enabled=, ?prefix=, ?group= (keys bound
    to a group; a `user:<sub>` leaf's keys are one person's). Paginate: ?limit=, ?cursor= (opaque)

    Args:
        enabled (str | Unset):
        prefix (str | Unset):
        group (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        include (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | KeyPageView
    """

    return sync_detailed(
        client=client,
        enabled=enabled,
        prefix=prefix,
        group=group,
        limit=limit,
        cursor=cursor,
        include=include,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    enabled: str | Unset = UNSET,
    prefix: str | Unset = UNSET,
    group: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    include: str | Unset = UNSET,
) -> Response[Error | KeyPageView]:
    """List virtual keys (metadata only; never secrets). Filters: ?enabled=, ?prefix=, ?group= (keys bound
    to a group; a `user:<sub>` leaf's keys are one person's). Paginate: ?limit=, ?cursor= (opaque)

    Args:
        enabled (str | Unset):
        prefix (str | Unset):
        group (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        include (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | KeyPageView]
    """

    kwargs = _get_kwargs(
        enabled=enabled,
        prefix=prefix,
        group=group,
        limit=limit,
        cursor=cursor,
        include=include,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    enabled: str | Unset = UNSET,
    prefix: str | Unset = UNSET,
    group: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    include: str | Unset = UNSET,
) -> Error | KeyPageView | None:
    """List virtual keys (metadata only; never secrets). Filters: ?enabled=, ?prefix=, ?group= (keys bound
    to a group; a `user:<sub>` leaf's keys are one person's). Paginate: ?limit=, ?cursor= (opaque)

    Args:
        enabled (str | Unset):
        prefix (str | Unset):
        group (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        include (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | KeyPageView
    """

    return (
        await asyncio_detailed(
            client=client,
            enabled=enabled,
            prefix=prefix,
            group=group,
            limit=limit,
            cursor=cursor,
            include=include,
        )
    ).parsed
