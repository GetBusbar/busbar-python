from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.verify_view import VerifyView
from ...types import Response, _build_response_async, _decode_json


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/verify",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | VerifyView | None:
    if response.status_code == 200:
        try:
            response_200 = VerifyView.from_dict(_decode_json(response.content))

            return response_200
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            exc.status_code = response.status_code  # type: ignore[attr-defined]
            exc.content = response.content  # type: ignore[attr-defined]
            raise
    if response.status_code == 401:
        try:
            response_401 = Error.from_dict(_decode_json(response.content))

            return response_401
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | VerifyView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | VerifyView]:
    """Verify this node's ledger: its priced counts, journal and audit chains

     The ledger's counts must price under the rate card, journal records must verify at restart, and the
    amendment chain and the retained and stored audit chains must keep their hash links, record sequence
    and signatures. No balance checkpoints are sealed on this release (money is computed on every read
    as rate card x ledger), so `checkpoints`, `since`, `book_verified` and `discrepancies` are not
    applicable and answer as constants, kept for API stability. A failed verification is still a 200:
    `ok` is the answer and `findings` says why. A read: it mutates nothing and needs `read-only`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | VerifyView]
    """

    kwargs = _get_kwargs()

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Error | VerifyView | None:
    """Verify this node's ledger: its priced counts, journal and audit chains

     The ledger's counts must price under the rate card, journal records must verify at restart, and the
    amendment chain and the retained and stored audit chains must keep their hash links, record sequence
    and signatures. No balance checkpoints are sealed on this release (money is computed on every read
    as rate card x ledger), so `checkpoints`, `since`, `book_verified` and `discrepancies` are not
    applicable and answer as constants, kept for API stability. A failed verification is still a 200:
    `ok` is the answer and `findings` says why. A read: it mutates nothing and needs `read-only`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | VerifyView
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | VerifyView]:
    """Verify this node's ledger: its priced counts, journal and audit chains

     The ledger's counts must price under the rate card, journal records must verify at restart, and the
    amendment chain and the retained and stored audit chains must keep their hash links, record sequence
    and signatures. No balance checkpoints are sealed on this release (money is computed on every read
    as rate card x ledger), so `checkpoints`, `since`, `book_verified` and `discrepancies` are not
    applicable and answer as constants, kept for API stability. A failed verification is still a 200:
    `ok` is the answer and `findings` says why. A read: it mutates nothing and needs `read-only`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | VerifyView]
    """

    kwargs = _get_kwargs()

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Error | VerifyView | None:
    """Verify this node's ledger: its priced counts, journal and audit chains

     The ledger's counts must price under the rate card, journal records must verify at restart, and the
    amendment chain and the retained and stored audit chains must keep their hash links, record sequence
    and signatures. No balance checkpoints are sealed on this release (money is computed on every read
    as rate card x ledger), so `checkpoints`, `since`, `book_verified` and `discrepancies` are not
    applicable and answer as constants, kept for API stability. A failed verification is still a 200:
    `ok` is the answer and `findings` says why. A read: it mutates nothing and needs `read-only`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | VerifyView
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
