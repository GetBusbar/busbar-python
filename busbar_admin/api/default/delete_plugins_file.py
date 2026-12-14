from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset, _decode_json


def _get_kwargs(
    file: str,
    *,
    expected_archive_sha256: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}
    if not isinstance(expected_archive_sha256, Unset) and expected_archive_sha256 is not None:
        params["expected_archive_sha256"] = expected_archive_sha256

    if not isinstance(file, str):
        raise TypeError("path parameter file must be a string")
    if file == "":
        raise ValueError("path parameter file must not be empty")
    _path_file = str.__str__(file)

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/admin/plugins/{file}".format(
            file=quote(_path_file, safe="").replace(".", "%2E"),
        ),
        "params": params,
    }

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
            response_409 = Error.from_dict(_decode_json(response.content))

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    file: str,
    *,
    client: AuthenticatedClient,
    expected_archive_sha256: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Remove a dynamic-library plugin (library + manifest sidecar) from the plugins directory. A loaded
    store keeps running until the next store (re)load

    Args:
        file (str):
        expected_archive_sha256 (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        file=file,
        expected_archive_sha256=expected_archive_sha256,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    file: str,
    *,
    client: AuthenticatedClient,
    expected_archive_sha256: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | None:
    """Remove a dynamic-library plugin (library + manifest sidecar) from the plugins directory. A loaded
    store keeps running until the next store (re)load

    Args:
        file (str):
        expected_archive_sha256 (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return sync_detailed(
        file=file,
        client=client,
        expected_archive_sha256=expected_archive_sha256,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    file: str,
    *,
    client: AuthenticatedClient,
    expected_archive_sha256: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Remove a dynamic-library plugin (library + manifest sidecar) from the plugins directory. A loaded
    store keeps running until the next store (re)load

    Args:
        file (str):
        expected_archive_sha256 (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        file=file,
        expected_archive_sha256=expected_archive_sha256,
        idempotency_key=idempotency_key,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    file: str,
    *,
    client: AuthenticatedClient,
    expected_archive_sha256: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Any | Error | None:
    """Remove a dynamic-library plugin (library + manifest sidecar) from the plugins directory. A loaded
    store keeps running until the next store (re)load

    Args:
        file (str):
        expected_archive_sha256 (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            file=file,
            client=client,
            expected_archive_sha256=expected_archive_sha256,
            idempotency_key=idempotency_key,
        )
    ).parsed
