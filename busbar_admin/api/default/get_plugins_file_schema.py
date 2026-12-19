import re
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_plugins_file_schema_source import GetPluginsFileSchemaSource
from ...models.plugin_schema_view import PluginSchemaView
from ...types import UNSET, Response, Unset, _build_response_async, _decode_json


def _get_kwargs(
    file: str,
    *,
    source: GetPluginsFileSchemaSource | Unset = UNSET,
    expected_archive_sha256: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}
    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    if not isinstance(json_source, Unset) and json_source is not None:
        params["source"] = json_source
    if not isinstance(expected_archive_sha256, Unset):
        if not isinstance(expected_archive_sha256, str):
            raise TypeError("query parameter expected_archive_sha256 must be a string")
        if re.fullmatch("^[0-9a-f]{64}$", expected_archive_sha256) is None:
            raise ValueError("query parameter expected_archive_sha256 must match the declared pattern")
        params["expected_archive_sha256"] = expected_archive_sha256

    if not isinstance(file, str):
        raise TypeError("path parameter file must be a string")
    if file == "":
        raise ValueError("path parameter file must not be empty")
    _path_file = str.__str__(file)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/plugins/{file}/schema".format(
            file=quote(_path_file, safe="").replace(".", "%2E"),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | PluginSchemaView | None:
    if response.status_code == 200:
        try:
            response_200 = PluginSchemaView.from_dict(_decode_json(response.content))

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
) -> Response[Error | PluginSchemaView]:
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
    source: GetPluginsFileSchemaSource | Unset = UNSET,
    expected_archive_sha256: str | Unset = UNSET,
) -> Response[Error | PluginSchemaView]:
    """Read the settings JSON Schema for a module or configured hook from the current registry. An
    installed_archive lookup reads the named disk artifact and accepts an optional
    expected_archive_sha256 fence. The linked_statement selector returns 404.

    Args:
        file (str):
        source (GetPluginsFileSchemaSource | Unset):
        expected_archive_sha256 (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | PluginSchemaView]
    """

    kwargs = _get_kwargs(
        file=file,
        source=source,
        expected_archive_sha256=expected_archive_sha256,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    file: str,
    *,
    client: AuthenticatedClient,
    source: GetPluginsFileSchemaSource | Unset = UNSET,
    expected_archive_sha256: str | Unset = UNSET,
) -> Error | PluginSchemaView | None:
    """Read the settings JSON Schema for a module or configured hook from the current registry. An
    installed_archive lookup reads the named disk artifact and accepts an optional
    expected_archive_sha256 fence. The linked_statement selector returns 404.

    Args:
        file (str):
        source (GetPluginsFileSchemaSource | Unset):
        expected_archive_sha256 (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | PluginSchemaView
    """

    return sync_detailed(
        file=file,
        client=client,
        source=source,
        expected_archive_sha256=expected_archive_sha256,
    ).parsed


async def asyncio_detailed(
    file: str,
    *,
    client: AuthenticatedClient,
    source: GetPluginsFileSchemaSource | Unset = UNSET,
    expected_archive_sha256: str | Unset = UNSET,
) -> Response[Error | PluginSchemaView]:
    """Read the settings JSON Schema for a module or configured hook from the current registry. An
    installed_archive lookup reads the named disk artifact and accepts an optional
    expected_archive_sha256 fence. The linked_statement selector returns 404.

    Args:
        file (str):
        source (GetPluginsFileSchemaSource | Unset):
        expected_archive_sha256 (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | PluginSchemaView]
    """

    kwargs = _get_kwargs(
        file=file,
        source=source,
        expected_archive_sha256=expected_archive_sha256,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    file: str,
    *,
    client: AuthenticatedClient,
    source: GetPluginsFileSchemaSource | Unset = UNSET,
    expected_archive_sha256: str | Unset = UNSET,
) -> Error | PluginSchemaView | None:
    """Read the settings JSON Schema for a module or configured hook from the current registry. An
    installed_archive lookup reads the named disk artifact and accepts an optional
    expected_archive_sha256 fence. The linked_statement selector returns 404.

    Args:
        file (str):
        source (GetPluginsFileSchemaSource | Unset):
        expected_archive_sha256 (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | PluginSchemaView
    """

    return (
        await asyncio_detailed(
            file=file,
            client=client,
            source=source,
            expected_archive_sha256=expected_archive_sha256,
        )
    ).parsed
