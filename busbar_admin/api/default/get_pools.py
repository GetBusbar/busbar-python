from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.page_pool_detail_view import PagePoolDetailView
from ...models.page_pool_view import PagePoolView
from ...models.pool_member_status_view import PoolMemberStatusView
from ...types import UNSET, Response, Unset, _decode_json


def _get_kwargs(
    *,
    detail: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    if not isinstance(detail, Unset) and detail is not None:
        params["detail"] = detail

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/pools",
        "params": params,
    }

    return _kwargs


_LIVE_MEMBER_FIELDS = frozenset(
    {
        "usable",
        "cooldown_remaining_seconds",
        "available_concurrency",
        "inflight",
        "latency_ms",
        "ok",
        "err",
        "dead",
        "trip_count",
        "last_trip_at",
    }
)


def _parse_pool_page(response: httpx2.Response, detail: str | Unset) -> PagePoolView | PagePoolDetailView:
    try:
        detail = response.request.url.params.get("detail", "")
    except RuntimeError:
        # Standalone responses do not have a request.
        pass
    data = _decode_json(response.content)
    pools = data["items"]
    has_live_members = any(
        _LIVE_MEMBER_FIELDS.intersection(member)
        for pool in pools
        for member in pool["members"]
        if isinstance(member, dict)
    )
    if not has_live_members and (detail != "true" or any(pool["members"] for pool in pools)):
        return PagePoolView.from_dict(data)
    try:
        return PagePoolDetailView.from_dict(data)
    except (ValueError, KeyError, TypeError, AttributeError):
        for pool_index, pool in enumerate(pools):
            for member_index, member in enumerate(pool["members"]):
                try:
                    PoolMemberStatusView.from_dict(member)
                except (ValueError, KeyError, TypeError, AttributeError) as exc:
                    raise ValueError(
                        f"Invalid pool detail at items[{pool_index}].members[{member_index}]: {exc}"
                    ) from exc
        raise


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response, detail: str | Unset = UNSET
) -> Error | PagePoolDetailView | PagePoolView | None:
    if response.status_code == 200:
        return _parse_pool_page(response, detail)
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
    if response.status_code == 413:
        try:
            response_413 = Error.from_dict(_decode_json(response.content))

            return response_413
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
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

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
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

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
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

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
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | PagePoolDetailView | PagePoolView
    """

    return (
        await asyncio_detailed(
            client=client,
            detail=detail,
        )
    ).parsed
