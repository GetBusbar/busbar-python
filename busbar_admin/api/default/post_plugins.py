from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.install_plugin_req import InstallPluginReq
from ...models.plugin_install_view import PluginInstallView
from ...types import (
    UNSET,
    Response,
    Unset,
    _build_response_async,
    _decode_json,
    _DeferredJSONBody,
    _idempotency_key,
)


def _build_kwargs(
    *,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/plugins",
    }

    if _defer_json:
        _kwargs["json"] = _DeferredJSONBody(body)
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _get_kwargs(
    *,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PluginInstallView | None:
    if response.status_code == 201:
        try:
            response_201 = PluginInstallView.from_dict(_decode_json(response.content))

            return response_201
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
) -> Response[Error | PluginInstallView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | PluginInstallView]:
    """Install a dynamic-library store plugin: upload the library (base64) + optional signed manifest; the
    engine RE-VERIFIES against the running trust posture, validates the store ABI, and writes it
    atomically into the plugins directory. Takes effect on the next store (re)load

    Args:
        idempotency_key (str | Unset):
        body (InstallPluginReq): The `POST /api/v1/admin/plugins` request body: install a SIGNED
            plugin tarball. The tarball
            bytes ride as base64 (`tarball_b64`): a plugin artifact is opaque binary, so base64 keeps
            it a
            clean JSON field. The engine RE-VERIFIES the contained signed manifest server-side against
            the
            running `plugins.*` trust posture (the client is never trusted). `file` is the bare
            `.tar.gz`
            filename to store it under (storage only; identity comes from the signed manifest inside).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | PluginInstallView]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | PluginInstallView | None:
    """Install a dynamic-library store plugin: upload the library (base64) + optional signed manifest; the
    engine RE-VERIFIES against the running trust posture, validates the store ABI, and writes it
    atomically into the plugins directory. Takes effect on the next store (re)load

    Args:
        idempotency_key (str | Unset):
        body (InstallPluginReq): The `POST /api/v1/admin/plugins` request body: install a SIGNED
            plugin tarball. The tarball
            bytes ride as base64 (`tarball_b64`): a plugin artifact is opaque binary, so base64 keeps
            it a
            clean JSON field. The engine RE-VERIFIES the contained signed manifest server-side against
            the
            running `plugins.*` trust posture (the client is never trusted). `file` is the bare
            `.tar.gz`
            filename to store it under (storage only; identity comes from the signed manifest inside).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | PluginInstallView
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | PluginInstallView]:
    """Install a dynamic-library store plugin: upload the library (base64) + optional signed manifest; the
    engine RE-VERIFIES against the running trust posture, validates the store ABI, and writes it
    atomically into the plugins directory. Takes effect on the next store (re)load

    Args:
        idempotency_key (str | Unset):
        body (InstallPluginReq): The `POST /api/v1/admin/plugins` request body: install a SIGNED
            plugin tarball. The tarball
            bytes ride as base64 (`tarball_b64`): a plugin artifact is opaque binary, so base64 keeps
            it a
            clean JSON field. The engine RE-VERIFIES the contained signed manifest server-side against
            the
            running `plugins.*` trust posture (the client is never trusted). `file` is the bare
            `.tar.gz`
            filename to store it under (storage only; identity comes from the signed manifest inside).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | PluginInstallView]
    """

    kwargs = _build_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InstallPluginReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | PluginInstallView | None:
    """Install a dynamic-library store plugin: upload the library (base64) + optional signed manifest; the
    engine RE-VERIFIES against the running trust posture, validates the store ABI, and writes it
    atomically into the plugins directory. Takes effect on the next store (re)load

    Args:
        idempotency_key (str | Unset):
        body (InstallPluginReq): The `POST /api/v1/admin/plugins` request body: install a SIGNED
            plugin tarball. The tarball
            bytes ride as base64 (`tarball_b64`): a plugin artifact is opaque binary, so base64 keeps
            it a
            clean JSON field. The engine RE-VERIFIES the contained signed manifest server-side against
            the
            running `plugins.*` trust posture (the client is never trusted). `file` is the bare
            `.tar.gz`
            filename to store it under (storage only; identity comes from the signed manifest inside).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | PluginInstallView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
