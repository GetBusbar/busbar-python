import re
from collections.abc import Sequence
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.view_page import ViewPage
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    kind: str,
    id: str,
    view: str,
    *,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    step_s: int | Unset = UNSET,
    filter_: str | Sequence[str] | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(from_ms, Unset):
        if not isinstance(from_ms, int) or isinstance(from_ms, bool):
            raise TypeError("query parameter from_ms must be an integer")
        if from_ms < 0:
            raise ValueError("query parameter from_ms must be >= 0")
        params["from_ms"] = from_ms
    if not isinstance(to_ms, Unset):
        if not isinstance(to_ms, int) or isinstance(to_ms, bool):
            raise TypeError("query parameter to_ms must be an integer")
        if to_ms < 0:
            raise ValueError("query parameter to_ms must be >= 0")
        params["to_ms"] = to_ms
    if not isinstance(step_s, Unset):
        if not isinstance(step_s, int) or isinstance(step_s, bool):
            raise TypeError("query parameter step_s must be an integer")
        if step_s < 0:
            raise ValueError("query parameter step_s must be >= 0")
        params["step_s"] = step_s
    if not isinstance(filter_, Unset) and filter_ is not None:
        if isinstance(filter_, (bytes, bytearray)) or not isinstance(filter_, Sequence):
            raise TypeError("filter_ must be a string or sequence of strings")
        filters = [filter_] if isinstance(filter_, str) else list(filter_)
        if not all(isinstance(item, str) for item in filters):
            raise TypeError("filter_ must be a string or sequence of strings")
        if not all(re.fullmatch("^[^:]+:.*$", item) for item in filters):
            raise ValueError("query parameter filter must match the declared pattern")
        params["filter"] = filter_ if isinstance(filter_, str) else filters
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

    if not isinstance(kind, str):
        raise TypeError("path parameter kind must be a string")
    if kind == "":
        raise ValueError("path parameter kind must not be empty")
    _path_kind = str.__str__(kind)
    if not isinstance(id, str):
        raise TypeError("path parameter id must be a string")
    if id == "":
        raise ValueError("path parameter id must not be empty")
    _path_id = str.__str__(id)
    if not isinstance(view, str):
        raise TypeError("path parameter view must be a string")
    if view == "":
        raise ValueError("path parameter view must not be empty")
    _path_view = str.__str__(view)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/kinds/{kind}/instances/{id}/views/{view}".format(
            kind=quote(_path_kind, safe="").replace(".", "%2E"),
            id=quote(_path_id, safe="").replace(".", "%2E"),
            view=quote(_path_view, safe="").replace(".", "%2E"),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ViewPage | None:
    if response.status_code == 200:
        try:
            response_200 = ViewPage.from_dict(_decode_json(response.content))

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
    if response.status_code == 404:
        try:
            response_404 = Error.from_dict(_decode_json(response.content))

            return response_404
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if response.status_code == 410:
        try:
            response_410 = Error.from_dict(_decode_json(response.content))

            return response_410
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ViewPage]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    kind: str,
    id: str,
    view: str,
    *,
    client: AuthenticatedClient,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    step_s: int | Unset = UNSET,
    filter_: str | Sequence[str] | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | ViewPage]:
    """One view of an instance: generic rows

     `{fields, rows, next_cursor, as_of}`: each row a positional array in `fields` order, each cell in
    its type's one wire encoding. `filter=<field>:<value>` (repeatable) is an exact match on a dimension
    or id field. Times are in milliseconds, steps in seconds. The cursor is valid while the ordered
    filtered rows and fields are unchanged. On 410, restart without a cursor.

    Args:
        kind (str):
        id (str):
        view (str):
        from_ms (int | Unset):
        to_ms (int | Unset):
        step_s (int | Unset):
        filter_ (str | Sequence[str] | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | ViewPage]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
        view=view,
        from_ms=from_ms,
        to_ms=to_ms,
        step_s=step_s,
        filter_=filter_,
        cursor=cursor,
        limit=limit,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    kind: str,
    id: str,
    view: str,
    *,
    client: AuthenticatedClient,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    step_s: int | Unset = UNSET,
    filter_: str | Sequence[str] | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | ViewPage | None:
    """One view of an instance: generic rows

     `{fields, rows, next_cursor, as_of}`: each row a positional array in `fields` order, each cell in
    its type's one wire encoding. `filter=<field>:<value>` (repeatable) is an exact match on a dimension
    or id field. Times are in milliseconds, steps in seconds. The cursor is valid while the ordered
    filtered rows and fields are unchanged. On 410, restart without a cursor.

    Args:
        kind (str):
        id (str):
        view (str):
        from_ms (int | Unset):
        to_ms (int | Unset):
        step_s (int | Unset):
        filter_ (str | Sequence[str] | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | ViewPage
    """

    return sync_detailed(
        kind=kind,
        id=id,
        view=view,
        client=client,
        from_ms=from_ms,
        to_ms=to_ms,
        step_s=step_s,
        filter_=filter_,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    kind: str,
    id: str,
    view: str,
    *,
    client: AuthenticatedClient,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    step_s: int | Unset = UNSET,
    filter_: str | Sequence[str] | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | ViewPage]:
    """One view of an instance: generic rows

     `{fields, rows, next_cursor, as_of}`: each row a positional array in `fields` order, each cell in
    its type's one wire encoding. `filter=<field>:<value>` (repeatable) is an exact match on a dimension
    or id field. Times are in milliseconds, steps in seconds. The cursor is valid while the ordered
    filtered rows and fields are unchanged. On 410, restart without a cursor.

    Args:
        kind (str):
        id (str):
        view (str):
        from_ms (int | Unset):
        to_ms (int | Unset):
        step_s (int | Unset):
        filter_ (str | Sequence[str] | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | ViewPage]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
        view=view,
        from_ms=from_ms,
        to_ms=to_ms,
        step_s=step_s,
        filter_=filter_,
        cursor=cursor,
        limit=limit,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    kind: str,
    id: str,
    view: str,
    *,
    client: AuthenticatedClient,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    step_s: int | Unset = UNSET,
    filter_: str | Sequence[str] | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | ViewPage | None:
    """One view of an instance: generic rows

     `{fields, rows, next_cursor, as_of}`: each row a positional array in `fields` order, each cell in
    its type's one wire encoding. `filter=<field>:<value>` (repeatable) is an exact match on a dimension
    or id field. Times are in milliseconds, steps in seconds. The cursor is valid while the ordered
    filtered rows and fields are unchanged. On 410, restart without a cursor.

    Args:
        kind (str):
        id (str):
        view (str):
        from_ms (int | Unset):
        to_ms (int | Unset):
        step_s (int | Unset):
        filter_ (str | Sequence[str] | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | ViewPage
    """

    return (
        await asyncio_detailed(
            kind=kind,
            id=id,
            view=view,
            client=client,
            from_ms=from_ms,
            to_ms=to_ms,
            step_s=step_s,
            filter_=filter_,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
