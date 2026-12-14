from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.signing_key_rotate_view import SigningKeyRotateView
from ...types import Response, _decode_json


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/signing-key/rotate",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SigningKeyRotateView | None:
    if response.status_code == 200:
        response_200 = SigningKeyRotateView.from_dict(_decode_json(response.content))

        return response_200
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
    if response.status_code == 409:
        try:
            response_409 = Error.from_dict(_decode_json(response.content))

            return response_409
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
    if response.status_code == 500:
        try:
            response_500 = Error.from_dict(_decode_json(response.content))

            return response_500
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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SigningKeyRotateView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | SigningKeyRotateView]:
    """ROTATE the busbar key-signing key. Rotation is REVOKE-ALL by design: a new signing key means every
    token minted under the OLD key stops verifying, so every outstanding key must be re-minted. 1.5.0 is
    single-key, so this reports the intent + current kid; the actual swap is an operator action (replace
    auth.signing_key / the persisted key file and restart/reload every node in lockstep) (1.5.0)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | SigningKeyRotateView]
    """

    kwargs = _get_kwargs()

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Error | SigningKeyRotateView | None:
    """ROTATE the busbar key-signing key. Rotation is REVOKE-ALL by design: a new signing key means every
    token minted under the OLD key stops verifying, so every outstanding key must be re-minted. 1.5.0 is
    single-key, so this reports the intent + current kid; the actual swap is an operator action (replace
    auth.signing_key / the persisted key file and restart/reload every node in lockstep) (1.5.0)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | SigningKeyRotateView
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | SigningKeyRotateView]:
    """ROTATE the busbar key-signing key. Rotation is REVOKE-ALL by design: a new signing key means every
    token minted under the OLD key stops verifying, so every outstanding key must be re-minted. 1.5.0 is
    single-key, so this reports the intent + current kid; the actual swap is an operator action (replace
    auth.signing_key / the persisted key file and restart/reload every node in lockstep) (1.5.0)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | SigningKeyRotateView]
    """

    kwargs = _get_kwargs()

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Error | SigningKeyRotateView | None:
    """ROTATE the busbar key-signing key. Rotation is REVOKE-ALL by design: a new signing key means every
    token minted under the OLD key stops verifying, so every outstanding key must be re-minted. 1.5.0 is
    single-key, so this reports the intent + current kid; the actual swap is an operator action (replace
    auth.signing_key / the persisted key file and restart/reload every node in lockstep) (1.5.0)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | SigningKeyRotateView
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
