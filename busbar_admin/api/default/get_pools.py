from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.page_pool_detail_view import PagePoolDetailView
from ...models.page_pool_view import PagePoolView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    detail: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if detail is not UNSET and detail is not None:
        params["detail"] = detail

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/pools",
        "params": params,
    }

    return _kwargs


def _parse_response_200(data: object) -> PagePoolDetailView | PagePoolView:
    try:
        if isinstance(data, dict):
            componentsschemas_pool_list_view_type_0 = PagePoolView.from_dict(data)

            return componentsschemas_pool_list_view_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    if not isinstance(data, dict):
        raise TypeError()
    componentsschemas_pool_list_view_type_1 = PagePoolDetailView.from_dict(data)

    return componentsschemas_pool_list_view_type_1
    raise ValueError("Invalid value for response_200")


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response, detail: str | Unset = UNSET
) -> Error | PagePoolDetailView | PagePoolView | None:
    if response.status_code == 200:
        if detail == "true":
            data = response.json()
            try:
                return PagePoolDetailView.from_dict(data)
            except (TypeError, ValueError, AttributeError, KeyError):
                # Older servers may still return the summary shape.
                return PagePoolView.from_dict(data)

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    try:
        response_default = Error.from_dict(response.json())

        return response_default

    except (ValueError, KeyError, TypeError, AttributeError):
        # An intermediary may return an undocumented non-JSON or malformed body.
        # Preserve the raw response and the caller's unexpected-status policy.
        if client.raise_on_unexpected_status:
            raise errors.UnexpectedStatus(response.status_code, response.content) from None
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response, detail: str | Unset = UNSET
) -> Response[Error | PagePoolDetailView | PagePoolView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response, detail=detail),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    detail: str | Unset = UNSET,
) -> Response[Error | PagePoolDetailView | PagePoolView]:
    """Pool topology (members + weights). ?detail=true inlines live member status (one call, no N+1)

    Args:
        detail (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PagePoolDetailView | PagePoolView]
    """

    kwargs = _get_kwargs(
        detail=detail,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response, detail=detail)


def sync(
    *,
    client: AuthenticatedClient,
    detail: str | Unset = UNSET,
) -> Error | PagePoolDetailView | PagePoolView | None:
    """Pool topology (members + weights). ?detail=true inlines live member status (one call, no N+1)

    Args:
        detail (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PagePoolDetailView | PagePoolView
    """

    return sync_detailed(
        client=client,
        detail=detail,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    detail: str | Unset = UNSET,
) -> Response[Error | PagePoolDetailView | PagePoolView]:
    """Pool topology (members + weights). ?detail=true inlines live member status (one call, no N+1)

    Args:
        detail (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PagePoolDetailView | PagePoolView]
    """

    kwargs = _get_kwargs(
        detail=detail,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response, detail=detail)


async def asyncio(
    *,
    client: AuthenticatedClient,
    detail: str | Unset = UNSET,
) -> Error | PagePoolDetailView | PagePoolView | None:
    """Pool topology (members + weights). ?detail=true inlines live member status (one call, no N+1)

    Args:
        detail (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PagePoolDetailView | PagePoolView
    """

    return (
        await asyncio_detailed(
            client=client,
            detail=detail,
        )
    ).parsed
