from collections.abc import Mapping
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.records_page import RecordsPage
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    *,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    wait: int | Unset = UNSET,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    key: str | Unset = UNSET,
    group: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    target: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    reason: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    attributes: Mapping[str, str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(cursor, Unset):
        if not isinstance(cursor, str):
            raise TypeError("query parameter cursor must be a string")
        params["cursor"] = cursor
    if not isinstance(limit, Unset):
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("query parameter limit must be an integer")
        if limit < 0:
            raise ValueError("query parameter limit must be >= 0")
        if limit > 1000:
            raise ValueError("query parameter limit must be <= 1000")
        params["limit"] = limit
    if not isinstance(wait, Unset):
        if not isinstance(wait, int) or isinstance(wait, bool):
            raise TypeError("query parameter wait must be an integer")
        if wait < 0:
            raise ValueError("query parameter wait must be >= 0")
        if wait > 30:
            raise ValueError("query parameter wait must be <= 30")
        params["wait"] = wait
    if not isinstance(from_ms, Unset):
        if not isinstance(from_ms, int) or isinstance(from_ms, bool):
            raise TypeError("query parameter from_ms must be an integer")
        if from_ms < 0:
            raise ValueError("query parameter from_ms must be >= 0")
        if from_ms > 18446744073709551615:
            raise ValueError("query parameter from_ms must be <= 18446744073709551615")
        params["from_ms"] = from_ms
    if not isinstance(to_ms, Unset):
        if not isinstance(to_ms, int) or isinstance(to_ms, bool):
            raise TypeError("query parameter to_ms must be an integer")
        if to_ms < 0:
            raise ValueError("query parameter to_ms must be >= 0")
        if to_ms > 18446744073709551615:
            raise ValueError("query parameter to_ms must be <= 18446744073709551615")
        params["to_ms"] = to_ms
    if not isinstance(kind, Unset):
        if not isinstance(kind, str):
            raise TypeError("query parameter kind must be a string")
        params["kind"] = kind
    if not isinstance(instance, Unset):
        if not isinstance(instance, str):
            raise TypeError("query parameter instance must be a string")
        params["instance"] = instance
    if not isinstance(key, Unset):
        if not isinstance(key, str):
            raise TypeError("query parameter key must be a string")
        params["key"] = key
    if not isinstance(group, Unset):
        if not isinstance(group, str):
            raise TypeError("query parameter group must be a string")
        params["group"] = group
    if not isinstance(provider, Unset):
        if not isinstance(provider, str):
            raise TypeError("query parameter provider must be a string")
        params["provider"] = provider
    if not isinstance(target, Unset):
        if not isinstance(target, str):
            raise TypeError("query parameter target must be a string")
        params["target"] = target
    if not isinstance(outcome, Unset):
        if not isinstance(outcome, str):
            raise TypeError("query parameter outcome must be a string")
        params["outcome"] = outcome
    if not isinstance(reason, Unset):
        if not isinstance(reason, str):
            raise TypeError("query parameter reason must be a string")
        params["reason"] = reason
    if not isinstance(unit, Unset):
        if not isinstance(unit, str):
            raise TypeError("query parameter unit must be a string")
        params["unit"] = unit
    if not isinstance(attributes, Unset):
        if not isinstance(attributes, Mapping):
            raise TypeError("attributes must be a mapping")
        for attr_name, attr_value in attributes.items():
            if not isinstance(attr_name, str) or not isinstance(attr_value, str):
                raise TypeError("attribute filter keys and values must be strings")
            if not attr_name:
                raise ValueError("attribute filter key must not be empty")
            params[f"attr.{attr_name}"] = attr_value

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/records",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RecordsPage | None:
    if response.status_code == 200:
        try:
            response_200 = RecordsPage.from_dict(_decode_json(response.content))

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | RecordsPage]:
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
    wait: int | Unset = UNSET,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    key: str | Unset = UNSET,
    group: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    target: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    reason: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    attributes: Mapping[str, str] | Unset = UNSET,
) -> Response[Error | RecordsPage]:
    """Per-unit records: the sealed audit chain, one record per unit, as a feed

     A read-time projection of this node's sealed per-unit audit records, oldest first. `next_cursor` is
    always a string; `complete: true` means caught up. With no cursor the feed starts at the oldest
    retained record. A request scans at most 10000 sealed records, so a filtered page may be short or
    empty with a cursor that continues. Records are per node: the `core/process` view `nodes` lists
    every node. Spend is priced at read by the rule `GET /usage` uses. A record's plane facts are its
    `attributes`, as its kind's `/kinds` row declares them (`record_attributes`); `attr.<name>=<value>`
    filters on one exactly, and an attribute no plane declares (or the `kind` filter's plane does not)
    is refused. A read: it mutates nothing and is never posture-gated.

    Args:
        cursor (str | Unset):
        limit (int | Unset):
        wait (int | Unset):
        from_ms (int | Unset):
        to_ms (int | Unset):
        kind (str | Unset):
        instance (str | Unset):
        key (str | Unset):
        group (str | Unset):
        provider (str | Unset):
        target (str | Unset):
        outcome (str | Unset):
        reason (str | Unset):
        unit (str | Unset):
            attributes (Mapping[str, str] | Unset): Exact record attribute filters emitted as `attr.<name>`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | RecordsPage]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
        wait=wait,
        from_ms=from_ms,
        to_ms=to_ms,
        kind=kind,
        instance=instance,
        key=key,
        group=group,
        provider=provider,
        target=target,
        outcome=outcome,
        reason=reason,
        unit=unit,
        attributes=attributes,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    wait: int | Unset = UNSET,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    key: str | Unset = UNSET,
    group: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    target: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    reason: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    attributes: Mapping[str, str] | Unset = UNSET,
) -> Error | RecordsPage | None:
    """Per-unit records: the sealed audit chain, one record per unit, as a feed

     A read-time projection of this node's sealed per-unit audit records, oldest first. `next_cursor` is
    always a string; `complete: true` means caught up. With no cursor the feed starts at the oldest
    retained record. A request scans at most 10000 sealed records, so a filtered page may be short or
    empty with a cursor that continues. Records are per node: the `core/process` view `nodes` lists
    every node. Spend is priced at read by the rule `GET /usage` uses. A record's plane facts are its
    `attributes`, as its kind's `/kinds` row declares them (`record_attributes`); `attr.<name>=<value>`
    filters on one exactly, and an attribute no plane declares (or the `kind` filter's plane does not)
    is refused. A read: it mutates nothing and is never posture-gated.

    Args:
        cursor (str | Unset):
        limit (int | Unset):
        wait (int | Unset):
        from_ms (int | Unset):
        to_ms (int | Unset):
        kind (str | Unset):
        instance (str | Unset):
        key (str | Unset):
        group (str | Unset):
        provider (str | Unset):
        target (str | Unset):
        outcome (str | Unset):
        reason (str | Unset):
        unit (str | Unset):
            attributes (Mapping[str, str] | Unset): Exact record attribute filters emitted as `attr.<name>`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | RecordsPage
    """

    return sync_detailed(
        client=client,
        cursor=cursor,
        limit=limit,
        wait=wait,
        from_ms=from_ms,
        to_ms=to_ms,
        kind=kind,
        instance=instance,
        key=key,
        group=group,
        provider=provider,
        target=target,
        outcome=outcome,
        reason=reason,
        unit=unit,
        attributes=attributes,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    wait: int | Unset = UNSET,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    key: str | Unset = UNSET,
    group: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    target: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    reason: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    attributes: Mapping[str, str] | Unset = UNSET,
) -> Response[Error | RecordsPage]:
    """Per-unit records: the sealed audit chain, one record per unit, as a feed

     A read-time projection of this node's sealed per-unit audit records, oldest first. `next_cursor` is
    always a string; `complete: true` means caught up. With no cursor the feed starts at the oldest
    retained record. A request scans at most 10000 sealed records, so a filtered page may be short or
    empty with a cursor that continues. Records are per node: the `core/process` view `nodes` lists
    every node. Spend is priced at read by the rule `GET /usage` uses. A record's plane facts are its
    `attributes`, as its kind's `/kinds` row declares them (`record_attributes`); `attr.<name>=<value>`
    filters on one exactly, and an attribute no plane declares (or the `kind` filter's plane does not)
    is refused. A read: it mutates nothing and is never posture-gated.

    Args:
        cursor (str | Unset):
        limit (int | Unset):
        wait (int | Unset):
        from_ms (int | Unset):
        to_ms (int | Unset):
        kind (str | Unset):
        instance (str | Unset):
        key (str | Unset):
        group (str | Unset):
        provider (str | Unset):
        target (str | Unset):
        outcome (str | Unset):
        reason (str | Unset):
        unit (str | Unset):
            attributes (Mapping[str, str] | Unset): Exact record attribute filters emitted as `attr.<name>`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | RecordsPage]
    """

    kwargs = _get_kwargs(
        cursor=cursor,
        limit=limit,
        wait=wait,
        from_ms=from_ms,
        to_ms=to_ms,
        kind=kind,
        instance=instance,
        key=key,
        group=group,
        provider=provider,
        target=target,
        outcome=outcome,
        reason=reason,
        unit=unit,
        attributes=attributes,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    wait: int | Unset = UNSET,
    from_ms: int | Unset = UNSET,
    to_ms: int | Unset = UNSET,
    kind: str | Unset = UNSET,
    instance: str | Unset = UNSET,
    key: str | Unset = UNSET,
    group: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    target: str | Unset = UNSET,
    outcome: str | Unset = UNSET,
    reason: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    attributes: Mapping[str, str] | Unset = UNSET,
) -> Error | RecordsPage | None:
    """Per-unit records: the sealed audit chain, one record per unit, as a feed

     A read-time projection of this node's sealed per-unit audit records, oldest first. `next_cursor` is
    always a string; `complete: true` means caught up. With no cursor the feed starts at the oldest
    retained record. A request scans at most 10000 sealed records, so a filtered page may be short or
    empty with a cursor that continues. Records are per node: the `core/process` view `nodes` lists
    every node. Spend is priced at read by the rule `GET /usage` uses. A record's plane facts are its
    `attributes`, as its kind's `/kinds` row declares them (`record_attributes`); `attr.<name>=<value>`
    filters on one exactly, and an attribute no plane declares (or the `kind` filter's plane does not)
    is refused. A read: it mutates nothing and is never posture-gated.

    Args:
        cursor (str | Unset):
        limit (int | Unset):
        wait (int | Unset):
        from_ms (int | Unset):
        to_ms (int | Unset):
        kind (str | Unset):
        instance (str | Unset):
        key (str | Unset):
        group (str | Unset):
        provider (str | Unset):
        target (str | Unset):
        outcome (str | Unset):
        reason (str | Unset):
        unit (str | Unset):
            attributes (Mapping[str, str] | Unset): Exact record attribute filters emitted as `attr.<name>`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | RecordsPage
    """

    return (
        await asyncio_detailed(
            client=client,
            cursor=cursor,
            limit=limit,
            wait=wait,
            from_ms=from_ms,
            to_ms=to_ms,
            kind=kind,
            instance=instance,
            key=key,
            group=group,
            provider=provider,
            target=target,
            outcome=outcome,
            reason=reason,
            unit=unit,
            attributes=attributes,
        )
    ).parsed
