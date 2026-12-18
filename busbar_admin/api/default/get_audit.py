from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.audit_page_view import AuditPageView
from ...models.error import Error
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    *,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    wait: str | Unset = UNSET,
    chain: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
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
        if limit < 1:
            raise ValueError("query parameter limit must be >= 1")
        if limit > 1000:
            raise ValueError("query parameter limit must be <= 1000")
        params["limit"] = limit
    if not isinstance(cursor, Unset):
        if not isinstance(cursor, str):
            raise TypeError("query parameter cursor must be a string")
        params["cursor"] = cursor
    if not isinstance(order, Unset):
        if not isinstance(order, str):
            raise TypeError("query parameter order must be a string")
        params["order"] = order
    if not isinstance(wait, Unset):
        if not isinstance(wait, str):
            raise TypeError("query parameter wait must be a string")
        params["wait"] = wait
    if not isinstance(chain, Unset):
        if not isinstance(chain, str):
            raise TypeError("query parameter chain must be a string")
        params["chain"] = chain

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/audit",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AuditPageView | Error | None:
    if response.status_code == 200:
        try:
            response_200 = AuditPageView.from_dict(_decode_json(response.content))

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
) -> Response[AuditPageView | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    wait: str | Unset = UNSET,
    chain: str | Unset = UNSET,
) -> Response[AuditPageView | Error]:
    """Admin audit log: every mutation with its outcome (newest first). Page: ?limit=, ?cursor=; returns
    {items, next_cursor}

    Args:
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        order (str | Unset):
        wait (str | Unset):
        chain (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[AuditPageView | Error]
    """

    kwargs = _get_kwargs(
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        cursor=cursor,
        order=order,
        wait=wait,
        chain=chain,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    wait: str | Unset = UNSET,
    chain: str | Unset = UNSET,
) -> AuditPageView | Error | None:
    """Admin audit log: every mutation with its outcome (newest first). Page: ?limit=, ?cursor=; returns
    {items, next_cursor}

    Args:
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        order (str | Unset):
        wait (str | Unset):
        chain (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        AuditPageView | Error
    """

    return sync_detailed(
        client=client,
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        cursor=cursor,
        order=order,
        wait=wait,
        chain=chain,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    wait: str | Unset = UNSET,
    chain: str | Unset = UNSET,
) -> Response[AuditPageView | Error]:
    """Admin audit log: every mutation with its outcome (newest first). Page: ?limit=, ?cursor=; returns
    {items, next_cursor}

    Args:
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        order (str | Unset):
        wait (str | Unset):
        chain (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[AuditPageView | Error]
    """

    kwargs = _get_kwargs(
        action=action,
        resource=resource,
        severity=severity,
        kind=kind,
        instance=instance,
        limit=limit,
        cursor=cursor,
        order=order,
        wait=wait,
        chain=chain,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    action: str | Unset = UNSET,
    resource: str | Unset = UNSET,
    severity: str | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    limit: int | Unset = 200,
    cursor: str | Unset = UNSET,
    order: str | Unset = UNSET,
    wait: str | Unset = UNSET,
    chain: str | Unset = UNSET,
) -> AuditPageView | Error | None:
    """Admin audit log: every mutation with its outcome (newest first). Page: ?limit=, ?cursor=; returns
    {items, next_cursor}

    Args:
        action (str | Unset):
        resource (str | Unset):
        severity (str | Unset):
        kind (str | Unset):
        instance (str | Unset):
        limit (int | Unset):  Default: 200.
        cursor (str | Unset):
        order (str | Unset):
        wait (str | Unset):
        chain (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        AuditPageView | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            action=action,
            resource=resource,
            severity=severity,
            kind=kind,
            instance=instance,
            limit=limit,
            cursor=cursor,
            order=order,
            wait=wait,
            chain=chain,
        )
    ).parsed
