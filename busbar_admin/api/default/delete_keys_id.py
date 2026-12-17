from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mutation_applied_error import MutationAppliedError
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    id: str,
    *,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(id, str):
        raise TypeError("path parameter id must be a string")
    if id == "":
        raise ValueError("path parameter id must not be empty")
    _path_id = str.__str__(id)

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/admin/keys/{id}".format(
            id=quote(_path_id, safe="").replace(".", "%2E"),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response_409(data: object) -> Error | MutationAppliedError:
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "error" in data
            and "effect" in data
            and "operation" in data
            and "resource" in data
            and "recovery" in data
            and "credential_recoverable" in data
        ):
            response_409_type_1 = MutationAppliedError.from_dict(data)

            return response_409_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "code" in data and "error" in data:
            response_409_type_0 = Error.from_dict(data)

            return response_409_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for response_409") from _last_err
    raise ValueError("Invalid value for response_409")


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | Error | MutationAppliedError | None:
    if response.status_code == 204:
        try:
            response_204 = cast(Any, None)
            return response_204
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            exc.status_code = response.status_code
            exc.content = response.content
            raise
    if response.status_code == 400:
        try:
            response_400 = Error.from_dict(_decode_json(response.content))

            return response_400
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 401:
        try:
            response_401 = Error.from_dict(_decode_json(response.content))

            return response_401
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 403:
        try:
            response_403 = Error.from_dict(_decode_json(response.content))

            return response_403
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 404:
        try:
            response_404 = Error.from_dict(_decode_json(response.content))

            return response_404
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 409:
        try:
            response_409 = _parse_response_409(_decode_json(response.content))

            return response_409
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 413:
        try:
            response_413 = Error.from_dict(_decode_json(response.content))

            return response_413
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 429:
        try:
            response_429 = Error.from_dict(_decode_json(response.content))

            return response_429
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 500:
        try:
            response_500 = Error.from_dict(_decode_json(response.content))

            return response_500
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    if response.status_code == 503:
        try:
            response_503 = Error.from_dict(_decode_json(response.content))

            return response_503
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
    try:
        response_default = Error.from_dict(_decode_json(response.content))

        return response_default
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        # An intermediary may return an undocumented non-JSON or malformed body.
        # None means success here, so always raise with the raw response.
        raise errors.UnexpectedStatus(response.status_code, response.content) from None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | Error | MutationAppliedError]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error | Error | MutationAppliedError]:
    """Revoke a key: it stops resolving immediately. Optional `If-Match` (the key's ETag)

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns a non-success status whose body cannot be parsed, or an undocumented status without a default response, regardless of Client.raise_on_unexpected_status, because a None result means success for this operation.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error | Error | MutationAppliedError]
    """

    kwargs = _get_kwargs(
        id=id,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | Error | MutationAppliedError | None:
    """Revoke a key: it stops resolving immediately. Optional `If-Match` (the key's ETag)

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns a non-success status whose body cannot be parsed, or an undocumented status without a default response, regardless of Client.raise_on_unexpected_status, because a None result means success for this operation.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error | Error | MutationAppliedError
    """

    return sync_detailed(
        id=id,
        client=client,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error | Error | MutationAppliedError]:
    """Revoke a key: it stops resolving immediately. Optional `If-Match` (the key's ETag)

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns a non-success status whose body cannot be parsed, or an undocumented status without a default response, regardless of Client.raise_on_unexpected_status, because a None result means success for this operation.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error | Error | MutationAppliedError]
    """

    kwargs = _get_kwargs(
        id=id,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | Error | MutationAppliedError | None:
    """Revoke a key: it stops resolving immediately. Optional `If-Match` (the key's ETag)

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns a non-success status whose body cannot be parsed, or an undocumented status without a default response, regardless of Client.raise_on_unexpected_status, because a None result means success for this operation.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error | Error | MutationAppliedError
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
