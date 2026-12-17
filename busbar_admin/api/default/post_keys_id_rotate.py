from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mutation_applied_error import MutationAppliedError
from ...models.rotated_key_view import RotatedKeyView
from ...types import UNSET, Response, Unset, _decode_json


def _get_kwargs(
    id: str,
    *,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(id, str):
        raise TypeError("path parameter id must be a string")
    if id == "":
        raise ValueError("path parameter id must not be empty")
    _path_id = str.__str__(id)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/keys/{id}/rotate".format(
            id=quote(_path_id, safe="").replace(".", "%2E"),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response_409(data: object) -> Error | MutationAppliedError:
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            response_409_type_1 = MutationAppliedError.from_dict(data)

            return response_409_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if not isinstance(data, dict):
        raise TypeError()
    response_409_type_0 = Error.from_dict(data)

    return response_409_type_0
    if _last_err is not None:
        raise ValueError("Invalid value for response_409") from _last_err
    raise ValueError("Invalid value for response_409")


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Error | MutationAppliedError | RotatedKeyView | None:
    if response.status_code == 200:
        response_200 = RotatedKeyView.from_dict(_decode_json(response.content))

        return response_200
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
            response_409 = _parse_response_409(_decode_json(response.content))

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
) -> Response[Error | Error | MutationAppliedError | RotatedKeyView]:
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
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Error | MutationAppliedError | RotatedKeyView]:
    """Mint a fresh secret in place (same id, budgets, usage). The new secret is shown once; the old stops
    resolving. Honors an `Idempotency-Key` header (per-principal, op+id-scoped, ~10min replay of a
    settled answer; a retry whose first attempt never settled is refused in flight, never rotated again;
    a malformed header is refused, never ignored)

    Args:
        id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented status whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | Error | MutationAppliedError | RotatedKeyView]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Error | Error | MutationAppliedError | RotatedKeyView | None:
    """Mint a fresh secret in place (same id, budgets, usage). The new secret is shown once; the old stops
    resolving. Honors an `Idempotency-Key` header (per-principal, op+id-scoped, ~10min replay of a
    settled answer; a retry whose first attempt never settled is refused in flight, never rotated again;
    a malformed header is refused, never ignored)

    Args:
        id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented status whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | Error | MutationAppliedError | RotatedKeyView
    """

    return sync_detailed(
        id=id,
        client=client,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Error | MutationAppliedError | RotatedKeyView]:
    """Mint a fresh secret in place (same id, budgets, usage). The new secret is shown once; the old stops
    resolving. Honors an `Idempotency-Key` header (per-principal, op+id-scoped, ~10min replay of a
    settled answer; a retry whose first attempt never settled is refused in flight, never rotated again;
    a malformed header is refused, never ignored)

    Args:
        id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented status whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | Error | MutationAppliedError | RotatedKeyView]
    """

    kwargs = _get_kwargs(
        id=id,
        idempotency_key=idempotency_key,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Error | Error | MutationAppliedError | RotatedKeyView | None:
    """Mint a fresh secret in place (same id, budgets, usage). The new secret is shown once; the old stops
    resolving. Honors an `Idempotency-Key` header (per-principal, op+id-scoped, ~10min replay of a
    settled answer; a retry whose first attempt never settled is refused in flight, never rotated again;
    a malformed header is refused, never ignored)

    Args:
        id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented status whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | Error | MutationAppliedError | RotatedKeyView
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            idempotency_key=idempotency_key,
        )
    ).parsed
