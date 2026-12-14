from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mutated_def_view import MutatedDefView
from ...models.put_identity_providers_name_body import PutIdentityProvidersNameBody
from ...types import UNSET, Response, Unset, _decode_json


def _get_kwargs(
    name: str,
    *,
    body: PutIdentityProvidersNameBody,
    if_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/admin/identity-providers/{name}".format(
            name=quote(str(name), safe="").replace(".", "%2E"),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MutatedDefView | None:
    if response.status_code == 200:
        response_200 = MutatedDefView.from_dict(_decode_json(response.content))

        return response_200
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
) -> Response[Error | MutatedDefView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PutIdentityProvidersNameBody,
    if_match: str | Unset = UNSET,
) -> Response[Error | MutatedDefView]:
    """Create or REPLACE one `identity-providers:` definition (upsert), persisted to the config overlay and
    applied by an atomic config swap. Boot-bound changes are reported in `reload_to_apply`; export
    instance membership, module and streams/fields projections require restart for push delivery, while
    existing same-module settings refresh live. A base-config-defined entry is 409 (edit config.yaml);
    RAISING `max_admin_scope` is refused outright (the trust ceiling is operator file policy)

    Args:
        name (str):
        if_match (str | Unset):
        body (PutIdentityProvidersNameBody): One `identity-providers:` DEFINITION, exactly as
            config.yaml spells it (`{module, settings, ...}`). Parsed into the section's
            `deny_unknown_fields` config struct, so an unknown key is the same loud reject the file
            would give. The accepted shape is the config file's own, documented in the configuration
            reference; it is not restated here because several of its types parse a wire shape that
            does not match their field layout.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | MutatedDefView]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
        if_match=if_match,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PutIdentityProvidersNameBody,
    if_match: str | Unset = UNSET,
) -> Error | MutatedDefView | None:
    """Create or REPLACE one `identity-providers:` definition (upsert), persisted to the config overlay and
    applied by an atomic config swap. Boot-bound changes are reported in `reload_to_apply`; export
    instance membership, module and streams/fields projections require restart for push delivery, while
    existing same-module settings refresh live. A base-config-defined entry is 409 (edit config.yaml);
    RAISING `max_admin_scope` is refused outright (the trust ceiling is operator file policy)

    Args:
        name (str):
        if_match (str | Unset):
        body (PutIdentityProvidersNameBody): One `identity-providers:` DEFINITION, exactly as
            config.yaml spells it (`{module, settings, ...}`). Parsed into the section's
            `deny_unknown_fields` config struct, so an unknown key is the same loud reject the file
            would give. The accepted shape is the config file's own, documented in the configuration
            reference; it is not restated here because several of its types parse a wire shape that
            does not match their field layout.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | MutatedDefView
    """

    return sync_detailed(
        name=name,
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PutIdentityProvidersNameBody,
    if_match: str | Unset = UNSET,
) -> Response[Error | MutatedDefView]:
    """Create or REPLACE one `identity-providers:` definition (upsert), persisted to the config overlay and
    applied by an atomic config swap. Boot-bound changes are reported in `reload_to_apply`; export
    instance membership, module and streams/fields projections require restart for push delivery, while
    existing same-module settings refresh live. A base-config-defined entry is 409 (edit config.yaml);
    RAISING `max_admin_scope` is refused outright (the trust ceiling is operator file policy)

    Args:
        name (str):
        if_match (str | Unset):
        body (PutIdentityProvidersNameBody): One `identity-providers:` DEFINITION, exactly as
            config.yaml spells it (`{module, settings, ...}`). Parsed into the section's
            `deny_unknown_fields` config struct, so an unknown key is the same loud reject the file
            would give. The accepted shape is the config file's own, documented in the configuration
            reference; it is not restated here because several of its types parse a wire shape that
            does not match their field layout.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Response[Error | MutatedDefView]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
        if_match=if_match,
    )

    response = await client._async_request(kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient,
    body: PutIdentityProvidersNameBody,
    if_match: str | Unset = UNSET,
) -> Error | MutatedDefView | None:
    """Create or REPLACE one `identity-providers:` definition (upsert), persisted to the config overlay and
    applied by an atomic config swap. Boot-bound changes are reported in `reload_to_apply`; export
    instance membership, module and streams/fields projections require restart for push delivery, while
    existing same-module settings refresh live. A base-config-defined entry is 409 (edit config.yaml);
    RAISING `max_admin_scope` is refused outright (the trust ceiling is operator file policy)

    Args:
        name (str):
        if_match (str | Unset):
        body (PutIdentityProvidersNameBody): One `identity-providers:` DEFINITION, exactly as
            config.yaml spells it (`{module, settings, ...}`). Parsed into the section's
            `deny_unknown_fields` config struct, so an unknown key is the same loud reject the file
            would give. The accepted shape is the config file's own, documented in the configuration
            reference; it is not restated here because several of its types parse a wire shape that
            does not match their field layout.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed as the default response and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.

    Returns:
        Error | MutatedDefView
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
