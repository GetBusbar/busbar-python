import re
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.config_document_mutation_view import ConfigDocumentMutationView
from ...models.config_settings_view import ConfigSettingsView
from ...models.error import Error
from ...models.put_config_settings_body_type_2 import PutConfigSettingsBodyType2
from ...models.put_config_settings_config_document_modification import PutConfigSettingsConfigDocumentModification
from ...models.put_config_settings_config_settings_replacement import PutConfigSettingsConfigSettingsReplacement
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
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    _base_headers: httpx2.Headers | None = None,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    if isinstance(body, PutConfigSettingsBodyType2):
        effective = httpx2.Headers(_base_headers)
        effective.update(headers)
        # Exact replay can reuse the original, now-stale ETag. Only the server checks freshness.
        tags = effective.get_list("If-Match")
        if len(tags) != 1 or not re.fullmatch(r'"[!#-~]+"', tags[0]):
            raise ValueError("instance_edit requires exactly one strong If-Match ETag")
        keys = effective.get_list("Idempotency-Key")
        if len(keys) != 1 or not re.fullmatch(r"[A-Za-z0-9._:-]{1,128}", keys[0]):
            raise ValueError("instance_edit requires exactly one valid Idempotency-Key")
        # The client can be replaced before dispatch. Send exactly the values we validated.
        headers["If-Match"] = tags[0]
        headers["Idempotency-Key"] = keys[0]

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/admin/config/settings",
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
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    _base_headers: httpx2.Headers | None = None,
) -> dict[str, Any]:
    return _build_kwargs(
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        _base_headers=_base_headers,
    )


def _parse_response_200(data: object) -> ConfigDocumentMutationView | ConfigSettingsView:
    _matched: Any = None
    _match_count = 0
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "applied" in data and "config_version" in data and "settings" in data:
            componentsschemas_config_settings_mutation_view_type_0 = ConfigSettingsView.from_dict(data)

            _matched = componentsschemas_config_settings_mutation_view_type_0
            _match_count += 1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if (
            isinstance(data, dict)
            and "applied" in data
            and "persisted" in data
            and "config_version" in data
            and "configuration" in data
        ):
            componentsschemas_config_settings_mutation_view_type_1 = ConfigDocumentMutationView.from_dict(data)

            _matched = componentsschemas_config_settings_mutation_view_type_1
            _match_count += 1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _match_count == 1:
        return _matched
    if _match_count > 1:
        raise ValueError("Ambiguous value for response_200")
    if _last_err is not None:
        raise ValueError("Invalid value for response_200") from _last_err
    raise ValueError("Invalid value for response_200")


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigDocumentMutationView | ConfigSettingsView | Error | None:
    if response.status_code == 200:
        try:
            response_200 = _parse_response_200(_decode_json(response.content))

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
) -> Response[ConfigDocumentMutationView | ConfigSettingsView | Error]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ConfigDocumentMutationView | ConfigSettingsView | Error]:
    """SET any single-value config section durably (1.5.0 full-config coverage): partial RootSettings
    merged onto the overlay, re-resolved + validated, swapped in. security/limits/… go live;
    listen/tls/admin_listen/admin_tls/admin_require_mtls/store are stored + flagged restart-to-apply
    (bound once at start / store reused across a hot reload). NEVER writes config.yaml

    Args:
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (PutConfigSettingsBodyType2 | PutConfigSettingsConfigDocumentModification |
            PutConfigSettingsConfigSettingsReplacement):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[ConfigDocumentMutationView | ConfigSettingsView | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        _base_headers=client.get_httpx_client().headers if isinstance(body, PutConfigSettingsBodyType2) else None,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ConfigDocumentMutationView | ConfigSettingsView | Error | None:
    """SET any single-value config section durably (1.5.0 full-config coverage): partial RootSettings
    merged onto the overlay, re-resolved + validated, swapped in. security/limits/… go live;
    listen/tls/admin_listen/admin_tls/admin_require_mtls/store are stored + flagged restart-to-apply
    (bound once at start / store reused across a hot reload). NEVER writes config.yaml

    Args:
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (PutConfigSettingsBodyType2 | PutConfigSettingsConfigDocumentModification |
            PutConfigSettingsConfigSettingsReplacement):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        ConfigDocumentMutationView | ConfigSettingsView | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ConfigDocumentMutationView | ConfigSettingsView | Error]:
    """SET any single-value config section durably (1.5.0 full-config coverage): partial RootSettings
    merged onto the overlay, re-resolved + validated, swapped in. security/limits/… go live;
    listen/tls/admin_listen/admin_tls/admin_require_mtls/store are stored + flagged restart-to-apply
    (bound once at start / store reused across a hot reload). NEVER writes config.yaml

    Args:
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (PutConfigSettingsBodyType2 | PutConfigSettingsConfigDocumentModification |
            PutConfigSettingsConfigSettingsReplacement):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[ConfigDocumentMutationView | ConfigSettingsView | Error]
    """

    kwargs = _build_kwargs(
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        _base_headers=client.get_async_httpx_client().headers if isinstance(body, PutConfigSettingsBodyType2) else None,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PutConfigSettingsBodyType2
    | PutConfigSettingsConfigDocumentModification
    | PutConfigSettingsConfigSettingsReplacement,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ConfigDocumentMutationView | ConfigSettingsView | Error | None:
    """SET any single-value config section durably (1.5.0 full-config coverage): partial RootSettings
    merged onto the overlay, re-resolved + validated, swapped in. security/limits/… go live;
    listen/tls/admin_listen/admin_tls/admin_require_mtls/store are stored + flagged restart-to-apply
    (bound once at start / store reused across a hot reload). NEVER writes config.yaml

    Args:
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (PutConfigSettingsBodyType2 | PutConfigSettingsConfigDocumentModification |
            PutConfigSettingsConfigSettingsReplacement):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        ConfigDocumentMutationView | ConfigSettingsView | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
