from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_overlay_section_section import DeleteOverlaySectionSection
from ...models.error import Error
from ...models.overlay_reset_view import OverlayResetView
from ...types import (
    UNSET,
    Response,
    Unset,
    _build_response_async,
    _decode_json,
    _idempotency_key,
)


def _get_kwargs(
    section: DeleteOverlaySectionSection,
    *,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    if not isinstance(section, str):
        raise TypeError("path parameter section must be a string")
    if section == "":
        raise ValueError("path parameter section must not be empty")
    _path_section = str.__str__(section)

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/api/v1/admin/overlay/{section}".format(
            section=quote(_path_section, safe="").replace(".", "%2E"),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | OverlayResetView | None:
    if response.status_code == 200:
        try:
            response_200 = OverlayResetView.from_dict(_decode_json(response.content))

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | OverlayResetView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    section: DeleteOverlaySectionSection,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | OverlayResetView]:
    """DISCARD a section's overlay mutations and revert it to base config.yaml (section ∈
    groups|hooks|root|plugin_versions|identity-providers|export). Per-section reset: the OTHER sections'
    overlay survives. A NEW config version; an already-empty section is an idempotent no-op
    (changed:false)

    Args:
        section (DeleteOverlaySectionSection):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | OverlayResetView]
    """

    kwargs = _get_kwargs(
        section=section,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    section: DeleteOverlaySectionSection,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | OverlayResetView | None:
    """DISCARD a section's overlay mutations and revert it to base config.yaml (section ∈
    groups|hooks|root|plugin_versions|identity-providers|export). Per-section reset: the OTHER sections'
    overlay survives. A NEW config version; an already-empty section is an idempotent no-op
    (changed:false)

    Args:
        section (DeleteOverlaySectionSection):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | OverlayResetView
    """

    return sync_detailed(
        section=section,
        client=client,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    section: DeleteOverlaySectionSection,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | OverlayResetView]:
    """DISCARD a section's overlay mutations and revert it to base config.yaml (section ∈
    groups|hooks|root|plugin_versions|identity-providers|export). Per-section reset: the OTHER sections'
    overlay survives. A NEW config version; an already-empty section is an idempotent no-op
    (changed:false)

    Args:
        section (DeleteOverlaySectionSection):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | OverlayResetView]
    """

    kwargs = _get_kwargs(
        section=section,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    section: DeleteOverlaySectionSection,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | OverlayResetView | None:
    """DISCARD a section's overlay mutations and revert it to base config.yaml (section ∈
    groups|hooks|root|plugin_versions|identity-providers|export). Per-section reset: the OTHER sections'
    overlay survives. A NEW config version; an already-empty section is an idempotent no-op
    (changed:false)

    Args:
        section (DeleteOverlaySectionSection):
        if_match (str | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | OverlayResetView
    """

    return (
        await asyncio_detailed(
            section=section,
            client=client,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
