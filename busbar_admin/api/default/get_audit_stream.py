from collections.abc import AsyncIterator, Iterator
from contextlib import aclosing, asynccontextmanager, closing, contextmanager
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import (
    UNSET,
    Response,
    Unset,
    _aiter_sse,
    _build_response_async,
    _decode_json,
    _iter_sse,
    _validate_sse_content_type,
)


def _get_kwargs(
    *,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(last_event_id, Unset):
        headers["Last-Event-ID"] = last_event_id

    params: dict[str, Any] = {}
    if not isinstance(chain, Unset):
        if not isinstance(chain, str):
            raise TypeError("query parameter chain must be a string")
        params["chain"] = chain
    if not isinstance(action, Unset):
        if not isinstance(action, str):
            raise TypeError("query parameter action must be a string")
        params["action"] = action
    if not isinstance(resource, Unset):
        if not isinstance(resource, str):
            raise TypeError("query parameter resource must be a string")
        params["resource"] = resource
    if not isinstance(severity, Unset):
        if not isinstance(severity, str):
            raise TypeError("query parameter severity must be a string")
        params["severity"] = severity
    if not isinstance(kind, Unset):
        if not isinstance(kind, str):
            raise TypeError("query parameter kind must be a string")
        params["kind"] = kind
    if not isinstance(instance, Unset):
        if not isinstance(instance, str):
            raise TypeError("query parameter instance must be a string")
        params["instance"] = instance
    if not isinstance(limit, Unset):
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("query parameter limit must be an integer")
        if limit < 0:
            raise ValueError("query parameter limit must be >= 0")
        if limit > 1000:
            raise ValueError("query parameter limit must be <= 1000")
        params["limit"] = limit

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/audit/stream",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str | None:
    if response.status_code == 200:
        try:
            _validate_sse_content_type(response)
            response_200 = response.text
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
    if response.status_code == 500:
        try:
            response_500 = Error.from_dict(_decode_json(response.content))

            return response_500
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> Response[Error | str]:
    """The admin audit log as a live event stream

     Every row `GET /audit` serves, of one chain, in `seq` order, as each is appended: event `audit`,
    `data` an `AuditEntry`, `id` the row's position. With no `Last-Event-ID` the stream starts at the
    oldest retained row. The grant that admits `GET /audit` admits it, and no other. Each event is `id`,
    `event` and one `data` line of compact JSON. With nothing to send for 30 seconds the stream writes a
    `:` comment line. At most one page is queued ahead of the reader; a reader that takes no event for
    30 seconds while that page is full is sent a `close` event (`reason` `slow_reader`) and the stream
    ends. A stream also ends with a `close` event when the node drains (`draining`), when the chain does
    not answer (`unavailable`) or when its position is no longer retained (`cursor_expired`). Reconnect
    with `Last-Event-ID` to read on.

    Buffers the response and returns only when the server closes the stream.
    Prefer stream_sync or stream_asyncio to receive events as they arrive.

    Args:
        chain (str | Unset):
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        chain=chain,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        last_event_id=last_event_id,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> Error | str | None:
    """The admin audit log as a live event stream

     Every row `GET /audit` serves, of one chain, in `seq` order, as each is appended: event `audit`,
    `data` an `AuditEntry`, `id` the row's position. With no `Last-Event-ID` the stream starts at the
    oldest retained row. The grant that admits `GET /audit` admits it, and no other. Each event is `id`,
    `event` and one `data` line of compact JSON. With nothing to send for 30 seconds the stream writes a
    `:` comment line. At most one page is queued ahead of the reader; a reader that takes no event for
    30 seconds while that page is full is sent a `close` event (`reason` `slow_reader`) and the stream
    ends. A stream also ends with a `close` event when the node drains (`draining`), when the chain does
    not answer (`unavailable`) or when its position is no longer retained (`cursor_expired`). Reconnect
    with `Last-Event-ID` to read on.

    Buffers the response and returns only when the server closes the stream.
    Prefer stream_sync or stream_asyncio to receive events as they arrive.

    Args:
        chain (str | Unset):
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | str
    """

    return sync_detailed(
        client=client,
        chain=chain,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        last_event_id=last_event_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> Response[Error | str]:
    """The admin audit log as a live event stream

     Every row `GET /audit` serves, of one chain, in `seq` order, as each is appended: event `audit`,
    `data` an `AuditEntry`, `id` the row's position. With no `Last-Event-ID` the stream starts at the
    oldest retained row. The grant that admits `GET /audit` admits it, and no other. Each event is `id`,
    `event` and one `data` line of compact JSON. With nothing to send for 30 seconds the stream writes a
    `:` comment line. At most one page is queued ahead of the reader; a reader that takes no event for
    30 seconds while that page is full is sent a `close` event (`reason` `slow_reader`) and the stream
    ends. A stream also ends with a `close` event when the node drains (`draining`), when the chain does
    not answer (`unavailable`) or when its position is no longer retained (`cursor_expired`). Reconnect
    with `Last-Event-ID` to read on.

    Buffers the response and returns only when the server closes the stream.
    Prefer stream_sync or stream_asyncio to receive events as they arrive.

    Args:
        chain (str | Unset):
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        chain=chain,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        last_event_id=last_event_id,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> Error | str | None:
    """The admin audit log as a live event stream

     Every row `GET /audit` serves, of one chain, in `seq` order, as each is appended: event `audit`,
    `data` an `AuditEntry`, `id` the row's position. With no `Last-Event-ID` the stream starts at the
    oldest retained row. The grant that admits `GET /audit` admits it, and no other. Each event is `id`,
    `event` and one `data` line of compact JSON. With nothing to send for 30 seconds the stream writes a
    `:` comment line. At most one page is queued ahead of the reader; a reader that takes no event for
    30 seconds while that page is full is sent a `close` event (`reason` `slow_reader`) and the stream
    ends. A stream also ends with a `close` event when the node drains (`draining`), when the chain does
    not answer (`unavailable`) or when its position is no longer retained (`cursor_expired`). Reconnect
    with `Last-Event-ID` to read on.

    Buffers the response and returns only when the server closes the stream.
    Prefer stream_sync or stream_asyncio to receive events as they arrive.

    Args:
        chain (str | Unset):
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            client=client,
            chain=chain,
            action=action,
            resource=resource,
            severity=severity,
            kind=kind,
            instance=instance,
            limit=limit,
            last_event_id=last_event_id,
        )
    ).parsed


@contextmanager
def stream_sync(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> Iterator[Iterator[str] | Response[Error | str]]:
    """Yield live UTF-8 SSE frames or a detailed response for a non-200 status.

    Frames use LF line endings and omit comment-only heartbeats. Each frame
    is limited by client.max_response_bytes after line ending normalization.
    Exiting closes the response.
    """
    kwargs = _get_kwargs(
        chain=chain,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        last_event_id=last_event_id,
    )
    kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
    with client._stream_request(kwargs) as response:
        if response.status_code != 200:
            yield _build_response(client=client, response=response)
        else:
            _validate_sse_content_type(response)
            with closing(_iter_sse(response.iter_bytes(), client.max_response_bytes)) as events:
                yield events


@asynccontextmanager
async def stream_asyncio(
    *,
    client: AuthenticatedClient,
    chain: str | Unset = UNSET,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    last_event_id: str | Unset = UNSET,
) -> AsyncIterator[AsyncIterator[str] | Response[Error | str]]:
    """Yield live UTF-8 SSE frames or a detailed response for a non-200 status.

    Frames use LF line endings and omit comment-only heartbeats. Each frame
    is limited by client.max_response_bytes after line ending normalization.
    Exiting closes the response.
    """
    kwargs = _get_kwargs(
        chain=chain,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        last_event_id=last_event_id,
    )
    kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
    async with client._async_stream_request(kwargs) as response:
        if response.status_code != 200:
            yield await _build_response_async(_build_response, client=client, response=response)
        else:
            _validate_sse_content_type(response)
            async with aclosing(_aiter_sse(response.aiter_bytes(), client.max_response_bytes)) as events:
                yield events
