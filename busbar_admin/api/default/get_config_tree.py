import re
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.config_tree_view import ConfigTreeView
from ...models.error import Error
from ...models.get_config_tree_layer import GetConfigTreeLayer
from ...models.get_config_tree_view import GetConfigTreeView
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    *,
    view: GetConfigTreeView | Unset = UNSET,
    layer: GetConfigTreeLayer | Unset = UNSET,
    section: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    if not isinstance(json_view, Unset) and json_view is not None:
        params["view"] = json_view
    json_layer: str | Unset = UNSET
    if not isinstance(layer, Unset):
        json_layer = layer.value

    if not isinstance(json_layer, Unset) and json_layer is not None:
        params["layer"] = json_layer
    if not isinstance(section, Unset):
        if not isinstance(section, str):
            raise TypeError("query parameter section must be a string")
        if re.fullmatch("^[^.]+(\\.[^.]+)*$", section) is None:
            raise ValueError("query parameter section must match the declared pattern")
        params["section"] = section

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/config/tree",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigTreeView | Error | None:
    if response.status_code == 200:
        try:
            response_200 = ConfigTreeView.from_dict(_decode_json(response.content))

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
) -> Response[ConfigTreeView | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    view: GetConfigTreeView | Unset = UNSET,
    layer: GetConfigTreeLayer | Unset = UNSET,
    section: str | Unset = UNSET,
) -> Response[ConfigTreeView | Error]:
    """The whole configuration, declared or effective, under the secret rule

     `view=effective` (the default) is the resolved generation: every section the kernel reads back
    (plugin and plane sections included) and `process`, the command-line and environment inputs.
    `view=declared` is the configuration as written, by `layer`: `base` (the operator's file as it
    stands), `overlay` (the Store overlay's per-section documents, tombstones, document-patch paths and
    version) or `merged` (both side by side, the default). `section=<dotted key>` narrows the sections
    served. Every secret position (a secret-named field, a plugin setting the plugin did not declare
    public, a private key) is `{set, secret_ref}`: never a value, never a hash of one; public key
    material is a `sha256` fingerprint. `digest` is over the projected sections. The ETag is the config
    ETag.

    Args:
        view (GetConfigTreeView | Unset):
        layer (GetConfigTreeLayer | Unset):
        section (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[ConfigTreeView | Error]
    """

    kwargs = _get_kwargs(
        view=view,
        layer=layer,
        section=section,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    view: GetConfigTreeView | Unset = UNSET,
    layer: GetConfigTreeLayer | Unset = UNSET,
    section: str | Unset = UNSET,
) -> ConfigTreeView | Error | None:
    """The whole configuration, declared or effective, under the secret rule

     `view=effective` (the default) is the resolved generation: every section the kernel reads back
    (plugin and plane sections included) and `process`, the command-line and environment inputs.
    `view=declared` is the configuration as written, by `layer`: `base` (the operator's file as it
    stands), `overlay` (the Store overlay's per-section documents, tombstones, document-patch paths and
    version) or `merged` (both side by side, the default). `section=<dotted key>` narrows the sections
    served. Every secret position (a secret-named field, a plugin setting the plugin did not declare
    public, a private key) is `{set, secret_ref}`: never a value, never a hash of one; public key
    material is a `sha256` fingerprint. `digest` is over the projected sections. The ETag is the config
    ETag.

    Args:
        view (GetConfigTreeView | Unset):
        layer (GetConfigTreeLayer | Unset):
        section (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        ConfigTreeView | Error
    """

    return sync_detailed(
        client=client,
        view=view,
        layer=layer,
        section=section,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    view: GetConfigTreeView | Unset = UNSET,
    layer: GetConfigTreeLayer | Unset = UNSET,
    section: str | Unset = UNSET,
) -> Response[ConfigTreeView | Error]:
    """The whole configuration, declared or effective, under the secret rule

     `view=effective` (the default) is the resolved generation: every section the kernel reads back
    (plugin and plane sections included) and `process`, the command-line and environment inputs.
    `view=declared` is the configuration as written, by `layer`: `base` (the operator's file as it
    stands), `overlay` (the Store overlay's per-section documents, tombstones, document-patch paths and
    version) or `merged` (both side by side, the default). `section=<dotted key>` narrows the sections
    served. Every secret position (a secret-named field, a plugin setting the plugin did not declare
    public, a private key) is `{set, secret_ref}`: never a value, never a hash of one; public key
    material is a `sha256` fingerprint. `digest` is over the projected sections. The ETag is the config
    ETag.

    Args:
        view (GetConfigTreeView | Unset):
        layer (GetConfigTreeLayer | Unset):
        section (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[ConfigTreeView | Error]
    """

    kwargs = _get_kwargs(
        view=view,
        layer=layer,
        section=section,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    view: GetConfigTreeView | Unset = UNSET,
    layer: GetConfigTreeLayer | Unset = UNSET,
    section: str | Unset = UNSET,
) -> ConfigTreeView | Error | None:
    """The whole configuration, declared or effective, under the secret rule

     `view=effective` (the default) is the resolved generation: every section the kernel reads back
    (plugin and plane sections included) and `process`, the command-line and environment inputs.
    `view=declared` is the configuration as written, by `layer`: `base` (the operator's file as it
    stands), `overlay` (the Store overlay's per-section documents, tombstones, document-patch paths and
    version) or `merged` (both side by side, the default). `section=<dotted key>` narrows the sections
    served. Every secret position (a secret-named field, a plugin setting the plugin did not declare
    public, a private key) is `{set, secret_ref}`: never a value, never a hash of one; public key
    material is a `sha256` fingerprint. `digest` is over the projected sections. The ETag is the config
    ETag.

    Args:
        view (GetConfigTreeView | Unset):
        layer (GetConfigTreeLayer | Unset):
        section (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        ConfigTreeView | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            view=view,
            layer=layer,
            section=section,
        )
    ).parsed
