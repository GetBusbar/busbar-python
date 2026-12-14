from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.store_restore_req import StoreRestoreReq
from ...types import Response, _decode_json


def _get_kwargs(
    *,
    body: StoreRestoreReq,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/store-restore",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
            return None
    if response.status_code == 401:
        try:
            response_401 = Error.from_dict(_decode_json(response.content))

            return response_401
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            return None
    if response.status_code == 403:
        try:
            response_403 = Error.from_dict(_decode_json(response.content))

            return response_403
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            return None
    if response.status_code == 404:
        try:
            response_404 = Error.from_dict(_decode_json(response.content))

            return response_404
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            return None
    if response.status_code == 413:
        try:
            response_413 = Error.from_dict(_decode_json(response.content))

            return response_413
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            return None
    if response.status_code == 429:
        try:
            response_429 = Error.from_dict(_decode_json(response.content))

            return response_429
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            return None
    if response.status_code == 503:
        try:
            response_503 = Error.from_dict(_decode_json(response.content))

            return response_503
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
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
    *,
    client: AuthenticatedClient,
    body: StoreRestoreReq,
) -> Response[Any | Error]:
    """Refused: the configured store has no restore operation (disaster recovery)

     Refused, always: the configured store has no restore operation, so this node restores nothing,
    records nothing and changes nothing. Restores happen off-node, with the store's own tooling. A body
    that names no `backup_ref` is refused 400 before anything else; an admitted call is refused 503
    `unavailable`, and the node logs one error line naming the verb.

    Args:
        body (StoreRestoreReq): `POST /store-restore`: the backup to restore. There is no default
            and no empty one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: StoreRestoreReq,
) -> Any | Error | None:
    """Refused: the configured store has no restore operation (disaster recovery)

     Refused, always: the configured store has no restore operation, so this node restores nothing,
    records nothing and changes nothing. Restores happen off-node, with the store's own tooling. A body
    that names no `backup_ref` is refused 400 before anything else; an admitted call is refused 503
    `unavailable`, and the node logs one error line naming the verb.

    Args:
        body (StoreRestoreReq): `POST /store-restore`: the backup to restore. There is no default
            and no empty one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: StoreRestoreReq,
) -> Response[Any | Error]:
    """Refused: the configured store has no restore operation (disaster recovery)

     Refused, always: the configured store has no restore operation, so this node restores nothing,
    records nothing and changes nothing. Restores happen off-node, with the store's own tooling. A body
    that names no `backup_ref` is refused 400 before anything else; an admitted call is refused 503
    `unavailable`, and the node logs one error line naming the verb.

    Args:
        body (StoreRestoreReq): `POST /store-restore`: the backup to restore. There is no default
            and no empty one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: StoreRestoreReq,
) -> Any | Error | None:
    """Refused: the configured store has no restore operation (disaster recovery)

     Refused, always: the configured store has no restore operation, so this node restores nothing,
    records nothing and changes nothing. Restores happen off-node, with the store's own tooling. A body
    that names no `backup_ref` is refused 400 before anything else; an admitted call is refused 503
    `unavailable`, and the node logs one error line naming the verb.

    Args:
        body (StoreRestoreReq): `POST /store-restore`: the backup to restore. There is no default
            and no empty one.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
