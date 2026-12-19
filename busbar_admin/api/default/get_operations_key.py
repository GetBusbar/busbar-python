from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.operation_view import OperationView
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    key: str,
    *,
    principal: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(principal, Unset):
        if not isinstance(principal, str):
            raise TypeError("query parameter principal must be a string")
        params["principal"] = principal

    if not isinstance(key, str):
        raise TypeError("path parameter key must be a string")
    if key == "":
        raise ValueError("path parameter key must not be empty")
    _path_key = str.__str__(key)
    if len(_path_key) > 128:
        raise ValueError("path parameter key must be at most 128 characters")

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/operations/{key}".format(
            key=quote(_path_key, safe="").replace(".", "%2E"),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OperationView | None:
    if response.status_code == 200:
        try:
            response_200 = OperationView.from_dict(_decode_json(response.content))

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
) -> Response[Error | OperationView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    principal: str | Unset = UNSET,
) -> Response[Error | OperationView]:
    """One idempotent operation, by its Idempotency-Key

     The caller's own operation under `Idempotency-Key`: `state` is one of `applied`, `rejected` or
    `in_flight`, with the status, the request digest, the times, the config generation it ran under, and
    the stored response. A 404 means the key is unknown or past retention. Only the principal that sent
    an operation reads it, at every scope: `?principal=` naming the caller is the same read, and naming
    any other principal is refused 403 `forbidden`, reason `foreign_principal`, before the key or the
    Store is read.

    Args:
        key (str):
        principal (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | OperationView]
    """

    kwargs = _get_kwargs(
        key=key,
        principal=principal,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    key: str,
    *,
    client: AuthenticatedClient,
    principal: str | Unset = UNSET,
) -> Error | OperationView | None:
    """One idempotent operation, by its Idempotency-Key

     The caller's own operation under `Idempotency-Key`: `state` is one of `applied`, `rejected` or
    `in_flight`, with the status, the request digest, the times, the config generation it ran under, and
    the stored response. A 404 means the key is unknown or past retention. Only the principal that sent
    an operation reads it, at every scope: `?principal=` naming the caller is the same read, and naming
    any other principal is refused 403 `forbidden`, reason `foreign_principal`, before the key or the
    Store is read.

    Args:
        key (str):
        principal (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | OperationView
    """

    return sync_detailed(
        key=key,
        client=client,
        principal=principal,
    ).parsed


async def asyncio_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    principal: str | Unset = UNSET,
) -> Response[Error | OperationView]:
    """One idempotent operation, by its Idempotency-Key

     The caller's own operation under `Idempotency-Key`: `state` is one of `applied`, `rejected` or
    `in_flight`, with the status, the request digest, the times, the config generation it ran under, and
    the stored response. A 404 means the key is unknown or past retention. Only the principal that sent
    an operation reads it, at every scope: `?principal=` naming the caller is the same read, and naming
    any other principal is refused 403 `forbidden`, reason `foreign_principal`, before the key or the
    Store is read.

    Args:
        key (str):
        principal (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | OperationView]
    """

    kwargs = _get_kwargs(
        key=key,
        principal=principal,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    key: str,
    *,
    client: AuthenticatedClient,
    principal: str | Unset = UNSET,
) -> Error | OperationView | None:
    """One idempotent operation, by its Idempotency-Key

     The caller's own operation under `Idempotency-Key`: `state` is one of `applied`, `rejected` or
    `in_flight`, with the status, the request digest, the times, the config generation it ran under, and
    the stored response. A 404 means the key is unknown or past retention. Only the principal that sent
    an operation reads it, at every scope: `?principal=` naming the caller is the same read, and naming
    any other principal is refused 403 `forbidden`, reason `foreign_principal`, before the key or the
    Store is read.

    Args:
        key (str):
        principal (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | OperationView
    """

    return (
        await asyncio_detailed(
            key=key,
            client=client,
            principal=principal,
        )
    ).parsed
