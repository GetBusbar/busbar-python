from http import HTTPStatus
from typing import Any, Literal, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response, _build_response_async


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/readyz",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Literal["not ready"] | Literal["ok"] | None:
    if response.status_code == 200:
        try:
            response_200 = cast("Literal['ok']", response.text)
            if response_200 != "ok":
                raise ValueError("response_200 must match const 'ok'")
            return response_200
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            exc.status_code = response.status_code  # type: ignore[attr-defined]
            exc.content = response.content  # type: ignore[attr-defined]
            raise
    if response.status_code == 503:
        try:
            response_503 = cast("Literal['not ready']", response.text)
            if response_503 != "not ready":
                raise ValueError("response_503 must match const 'not ready'")
            return response_503
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            if client.raise_on_unexpected_status:
                raise errors.UnexpectedStatus(response.status_code, response.content) from None
            return None
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Literal["not ready"] | Literal["ok"]]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Literal["not ready"] | Literal["ok"]]:
    """Admission readiness: the process admits new work (not stopping, the money journal accepts, every
    configured plane opened, a walked member usable). No credential

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Literal['not ready'] | Literal['ok']]
    """

    kwargs = _get_kwargs()

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Literal["not ready"] | Literal["ok"] | None:
    """Admission readiness: the process admits new work (not stopping, the money journal accepts, every
    configured plane opened, a walked member usable). No credential

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Literal['not ready'] | Literal['ok']
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Literal["not ready"] | Literal["ok"]]:
    """Admission readiness: the process admits new work (not stopping, the money journal accepts, every
    configured plane opened, a walked member usable). No credential

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Literal['not ready'] | Literal['ok']]
    """

    kwargs = _get_kwargs()

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Literal["not ready"] | Literal["ok"] | None:
    """Admission readiness: the process admits new work (not stopping, the money journal accepts, every
    configured plane opened, a walked member usable). No credential

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Literal['not ready'] | Literal['ok']
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
