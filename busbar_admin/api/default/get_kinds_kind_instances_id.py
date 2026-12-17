from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.describe import Describe
from ...models.error import Error
from ...types import Response, _build_response_async, _decode_json


def _get_kwargs(
    kind: str,
    id: str,
) -> dict[str, Any]:

    if not isinstance(kind, str):
        raise TypeError("path parameter kind must be a string")
    if kind == "":
        raise ValueError("path parameter kind must not be empty")
    _path_kind = str.__str__(kind)
    if not isinstance(id, str):
        raise TypeError("path parameter id must be a string")
    if id == "":
        raise ValueError("path parameter id must not be empty")
    _path_id = str.__str__(id)

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/admin/kinds/{kind}/instances/{id}".format(
            kind=quote(_path_kind, safe="").replace(".", "%2E"),
            id=quote(_path_id, safe="").replace(".", "%2E"),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Describe | Error | None:
    if response.status_code == 200:
        try:
            response_200 = Describe.from_dict(_decode_json(response.content))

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Describe | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    kind: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Describe | Error]:
    """Describe one instance

     Exactly the list-row members and `config` (under the secret rule: a secret position is `{set,
    secret_ref}`), `config_schema` (the image's schema, with `x-sensitive` beside `x-busbar-secret`),
    `state` and `state_schema` (the instance's own answer; core writes nothing into them), `runtime`
    (what core holds about a plugin instance; null for a core instance), `health`, `links`, `views` and
    `actions`. A plane instance also carries `provider_protocols`: the words a provider entry's
    `protocol` names that plane by, as its image states them. When that image declares a schema for its
    keys in a provider entry, the instance serves it in `provider_schema`.

    Args:
        kind (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Describe | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    kind: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Describe | Error | None:
    """Describe one instance

     Exactly the list-row members and `config` (under the secret rule: a secret position is `{set,
    secret_ref}`), `config_schema` (the image's schema, with `x-sensitive` beside `x-busbar-secret`),
    `state` and `state_schema` (the instance's own answer; core writes nothing into them), `runtime`
    (what core holds about a plugin instance; null for a core instance), `health`, `links`, `views` and
    `actions`. A plane instance also carries `provider_protocols`: the words a provider entry's
    `protocol` names that plane by, as its image states them. When that image declares a schema for its
    keys in a provider entry, the instance serves it in `provider_schema`.

    Args:
        kind (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Describe | Error
    """

    return sync_detailed(
        kind=kind,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    kind: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[Describe | Error]:
    """Describe one instance

     Exactly the list-row members and `config` (under the secret rule: a secret position is `{set,
    secret_ref}`), `config_schema` (the image's schema, with `x-sensitive` beside `x-busbar-secret`),
    `state` and `state_schema` (the instance's own answer; core writes nothing into them), `runtime`
    (what core holds about a plugin instance; null for a core instance), `health`, `links`, `views` and
    `actions`. A plane instance also carries `provider_protocols`: the words a provider entry's
    `protocol` names that plane by, as its image states them. When that image declares a schema for its
    keys in a provider entry, the instance serves it in `provider_schema`.

    Args:
        kind (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Describe | Error]
    """

    kwargs = _get_kwargs(
        kind=kind,
        id=id,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    kind: str,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Describe | Error | None:
    """Describe one instance

     Exactly the list-row members and `config` (under the secret rule: a secret position is `{set,
    secret_ref}`), `config_schema` (the image's schema, with `x-sensitive` beside `x-busbar-secret`),
    `state` and `state_schema` (the instance's own answer; core writes nothing into them), `runtime`
    (what core holds about a plugin instance; null for a core instance), `health`, `links`, `views` and
    `actions`. A plane instance also carries `provider_protocols`: the words a provider entry's
    `protocol` names that plane by, as its image states them. When that image declares a schema for its
    keys in a provider entry, the instance serves it in `provider_schema`.

    Args:
        kind (str):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Describe | Error
    """

    return (
        await asyncio_detailed(
            kind=kind,
            id=id,
            client=client,
        )
    ).parsed
