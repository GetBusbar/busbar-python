from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_view import KeyView
from ...models.mutation_applied_error import MutationAppliedError
from ...models.update_key_req import UpdateKeyReq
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
    id: str,
    *,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    if not isinstance(id, str):
        raise TypeError("path parameter id must be a string")
    if id == "":
        raise ValueError("path parameter id must not be empty")
    _path_id = str.__str__(id)

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v1/admin/keys/{id}".format(
            id=quote(_path_id, safe="").replace(".", "%2E"),
        ),
    }

    if _defer_json:
        _kwargs["json"] = _DeferredJSONBody(body)
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _get_kwargs(
    id: str,
    *,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        id=id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )


def _parse_response_409(data: object) -> Error | MutationAppliedError:
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "error" in data
            and "effect" in data
            and "operation" in data
            and "resource" in data
            and "recovery" in data
            and "credential_recoverable" in data
        ):
            response_409_type_1 = MutationAppliedError.from_dict(data)

            return response_409_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "code" in data and "error" in data:
            response_409_type_0 = Error.from_dict(data)

            return response_409_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for response_409") from _last_err
    raise ValueError("Invalid value for response_409")


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Error | MutationAppliedError | KeyView | None:
    if response.status_code == 200:
        try:
            response_200 = KeyView.from_dict(_decode_json(response.content))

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
            response_409 = _parse_response_409(_decode_json(response.content))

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
) -> Response[Error | Error | MutationAppliedError | KeyView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Error | MutationAppliedError | KeyView]:
    """Enable/disable a key or rebind its group. Optional `If-Match` for optimistic concurrency

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (UpdateKeyReq): Partial update to an existing key. Keys are PURE AUTH (1.5.0), so the
            mutable surface is
            auth-shaped only. Every field is optional; only the present ones change. The credential
            and name are
            immutable here (rotate/recreate for those); grants, labels and expiry are replaced in
            place.

            `group` is THREE-STATE via serde double-option (`Option<Option<String>>`):
            - absent (`#[serde(default)]` -> outer `None`): leave the binding unchanged.
            - JSON `null` (`Some(None)`): UNBIND to no group (authed + unlimited).
            - a value (`Some(Some(name))`): REBIND to that group (must exist; mint-parity check).

            A single `Option<T>` could not tell absent from present-null, so a binding could never be
            cleared once set. `enabled` is a plain `Option<bool>` (a bool has no clear state). The
            1.4.x
            per-key budget and rate cap fields are GONE: limits live on the group.

            Grants are each loaded plane's `allowed_<root term>` (a plane's member sets among the
            kinds it
            grants), lifted from the body before it is read here: each stated field replaces the key's
            grant
            of every kind its plane declares, by the mint's rules (a list = those items, `["*"]` alone
            = every
            item, `[]` = none); a kind not stated keeps its grant, except on a key minted with no
            grant at
            all, which is then held deny-by-default like a mint stating only these kinds. A field
            naming no
            loaded plane's grant is an unknown member and refuses the body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | Error | MutationAppliedError | KeyView]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | Error | MutationAppliedError | KeyView | None:
    """Enable/disable a key or rebind its group. Optional `If-Match` for optimistic concurrency

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (UpdateKeyReq): Partial update to an existing key. Keys are PURE AUTH (1.5.0), so the
            mutable surface is
            auth-shaped only. Every field is optional; only the present ones change. The credential
            and name are
            immutable here (rotate/recreate for those); grants, labels and expiry are replaced in
            place.

            `group` is THREE-STATE via serde double-option (`Option<Option<String>>`):
            - absent (`#[serde(default)]` -> outer `None`): leave the binding unchanged.
            - JSON `null` (`Some(None)`): UNBIND to no group (authed + unlimited).
            - a value (`Some(Some(name))`): REBIND to that group (must exist; mint-parity check).

            A single `Option<T>` could not tell absent from present-null, so a binding could never be
            cleared once set. `enabled` is a plain `Option<bool>` (a bool has no clear state). The
            1.4.x
            per-key budget and rate cap fields are GONE: limits live on the group.

            Grants are each loaded plane's `allowed_<root term>` (a plane's member sets among the
            kinds it
            grants), lifted from the body before it is read here: each stated field replaces the key's
            grant
            of every kind its plane declares, by the mint's rules (a list = those items, `["*"]` alone
            = every
            item, `[]` = none); a kind not stated keeps its grant, except on a key minted with no
            grant at
            all, which is then held deny-by-default like a mint stating only these kinds. A field
            naming no
            loaded plane's grant is an unknown member and refuses the body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | Error | MutationAppliedError | KeyView
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Error | MutationAppliedError | KeyView]:
    """Enable/disable a key or rebind its group. Optional `If-Match` for optimistic concurrency

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (UpdateKeyReq): Partial update to an existing key. Keys are PURE AUTH (1.5.0), so the
            mutable surface is
            auth-shaped only. Every field is optional; only the present ones change. The credential
            and name are
            immutable here (rotate/recreate for those); grants, labels and expiry are replaced in
            place.

            `group` is THREE-STATE via serde double-option (`Option<Option<String>>`):
            - absent (`#[serde(default)]` -> outer `None`): leave the binding unchanged.
            - JSON `null` (`Some(None)`): UNBIND to no group (authed + unlimited).
            - a value (`Some(Some(name))`): REBIND to that group (must exist; mint-parity check).

            A single `Option<T>` could not tell absent from present-null, so a binding could never be
            cleared once set. `enabled` is a plain `Option<bool>` (a bool has no clear state). The
            1.4.x
            per-key budget and rate cap fields are GONE: limits live on the group.

            Grants are each loaded plane's `allowed_<root term>` (a plane's member sets among the
            kinds it
            grants), lifted from the body before it is read here: each stated field replaces the key's
            grant
            of every kind its plane declares, by the mint's rules (a list = those items, `["*"]` alone
            = every
            item, `[]` = none); a kind not stated keeps its grant, except on a key minted with no
            grant at
            all, which is then held deny-by-default like a mint stating only these kinds. A field
            naming no
            loaded plane's grant is an unknown member and refuses the body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | Error | MutationAppliedError | KeyView]
    """

    kwargs = _build_kwargs(
        id=id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateKeyReq,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | Error | MutationAppliedError | KeyView | None:
    """Enable/disable a key or rebind its group. Optional `If-Match` for optimistic concurrency

    Args:
        id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (UpdateKeyReq): Partial update to an existing key. Keys are PURE AUTH (1.5.0), so the
            mutable surface is
            auth-shaped only. Every field is optional; only the present ones change. The credential
            and name are
            immutable here (rotate/recreate for those); grants, labels and expiry are replaced in
            place.

            `group` is THREE-STATE via serde double-option (`Option<Option<String>>`):
            - absent (`#[serde(default)]` -> outer `None`): leave the binding unchanged.
            - JSON `null` (`Some(None)`): UNBIND to no group (authed + unlimited).
            - a value (`Some(Some(name))`): REBIND to that group (must exist; mint-parity check).

            A single `Option<T>` could not tell absent from present-null, so a binding could never be
            cleared once set. `enabled` is a plain `Option<bool>` (a bool has no clear state). The
            1.4.x
            per-key budget and rate cap fields are GONE: limits live on the group.

            Grants are each loaded plane's `allowed_<root term>` (a plane's member sets among the
            kinds it
            grants), lifted from the body before it is read here: each stated field replaces the key's
            grant
            of every kind its plane declares, by the mint's rules (a list = those items, `["*"]` alone
            = every
            item, `[]` = none); a kind not stated keeps its grant, except on a key minted with no
            grant at
            all, which is then held deny-by-default like a mint stating only these kinds. A field
            naming no
            loaded plane's grant is an unknown member and refuses the body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | Error | MutationAppliedError | KeyView
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
