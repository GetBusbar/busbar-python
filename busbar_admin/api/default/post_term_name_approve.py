from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.member_approve_req import MemberApproveReq
from ...models.member_approve_view import MemberApproveView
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
    term: str,
    name: str,
    *,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    if not isinstance(term, str):
        raise TypeError("path parameter term must be a string")
    if term == "":
        raise ValueError("path parameter term must not be empty")
    _path_term = str.__str__(term)
    if not isinstance(name, str):
        raise TypeError("path parameter name must be a string")
    if name == "":
        raise ValueError("path parameter name must not be empty")
    _path_name = str.__str__(name)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/{term}/{name}/approve".format(
            term=quote(_path_term, safe="").replace(".", "%2E"),
            name=quote(_path_name, safe="").replace(".", "%2E"),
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
    term: str,
    name: str,
    *,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        term=term,
        name=name,
        body=body,
        idempotency_key=idempotency_key,
    )


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MemberApproveView | None:
    if response.status_code == 200:
        try:
            response_200 = MemberApproveView.from_dict(_decode_json(response.content))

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
) -> Response[Error | MemberApproveView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    term: str,
    name: str,
    *,
    client: AuthenticatedClient,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MemberApproveView]:
    """Approve the item a plane sighted at one of its members, at the reviewed fingerprint

     Addressed by the root config term a running plane declares (`{term}`) and the member's name. The
    plane's own sighting of the member records the item it offers and reports its fingerprint, and
    approves nothing; this approves that item's trust key `<instance>/<name>/<item>` at that
    fingerprint, the same decision `POST /trust/approve` makes. The fingerprint must equal the item's
    current sighting: an item that changed since it was reviewed is 409 `reviewed_digest_stale`, and
    nothing changes. A member with no sighted item under the term is 404 `unknown_resource`; a name that
    names more than one sighted item key (two instances of the plane, or two items) is 409
    `state_conflict` (approve the key through `POST /trust/approve`). The decision is kept durably
    before the answer; every attempt is audited once, as `trust_approve` naming the key when the trust
    book decided, else as `member_approve`. `Idempotency-Key` makes the request replayable as on `POST
    /trust/approve`, the key binding the member the path names with the body: the same key and body for
    another member is 409 `idempotency_mismatch`. `x-busbar-trust-effect` classifies every answer:
    `applied`, `not_applied` or `unknown`.

    Args:
        term (str):
        name (str):
        idempotency_key (str | Unset):
        body (MemberApproveReq): `POST /{term}/{name}/approve`: the item fingerprint the operator
            reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | MemberApproveView]
    """

    kwargs = _get_kwargs(
        term=term,
        name=name,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    term: str,
    name: str,
    *,
    client: AuthenticatedClient,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | MemberApproveView | None:
    """Approve the item a plane sighted at one of its members, at the reviewed fingerprint

     Addressed by the root config term a running plane declares (`{term}`) and the member's name. The
    plane's own sighting of the member records the item it offers and reports its fingerprint, and
    approves nothing; this approves that item's trust key `<instance>/<name>/<item>` at that
    fingerprint, the same decision `POST /trust/approve` makes. The fingerprint must equal the item's
    current sighting: an item that changed since it was reviewed is 409 `reviewed_digest_stale`, and
    nothing changes. A member with no sighted item under the term is 404 `unknown_resource`; a name that
    names more than one sighted item key (two instances of the plane, or two items) is 409
    `state_conflict` (approve the key through `POST /trust/approve`). The decision is kept durably
    before the answer; every attempt is audited once, as `trust_approve` naming the key when the trust
    book decided, else as `member_approve`. `Idempotency-Key` makes the request replayable as on `POST
    /trust/approve`, the key binding the member the path names with the body: the same key and body for
    another member is 409 `idempotency_mismatch`. `x-busbar-trust-effect` classifies every answer:
    `applied`, `not_applied` or `unknown`.

    Args:
        term (str):
        name (str):
        idempotency_key (str | Unset):
        body (MemberApproveReq): `POST /{term}/{name}/approve`: the item fingerprint the operator
            reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | MemberApproveView
    """

    return sync_detailed(
        term=term,
        name=name,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    term: str,
    name: str,
    *,
    client: AuthenticatedClient,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MemberApproveView]:
    """Approve the item a plane sighted at one of its members, at the reviewed fingerprint

     Addressed by the root config term a running plane declares (`{term}`) and the member's name. The
    plane's own sighting of the member records the item it offers and reports its fingerprint, and
    approves nothing; this approves that item's trust key `<instance>/<name>/<item>` at that
    fingerprint, the same decision `POST /trust/approve` makes. The fingerprint must equal the item's
    current sighting: an item that changed since it was reviewed is 409 `reviewed_digest_stale`, and
    nothing changes. A member with no sighted item under the term is 404 `unknown_resource`; a name that
    names more than one sighted item key (two instances of the plane, or two items) is 409
    `state_conflict` (approve the key through `POST /trust/approve`). The decision is kept durably
    before the answer; every attempt is audited once, as `trust_approve` naming the key when the trust
    book decided, else as `member_approve`. `Idempotency-Key` makes the request replayable as on `POST
    /trust/approve`, the key binding the member the path names with the body: the same key and body for
    another member is 409 `idempotency_mismatch`. `x-busbar-trust-effect` classifies every answer:
    `applied`, `not_applied` or `unknown`.

    Args:
        term (str):
        name (str):
        idempotency_key (str | Unset):
        body (MemberApproveReq): `POST /{term}/{name}/approve`: the item fingerprint the operator
            reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | MemberApproveView]
    """

    kwargs = _build_kwargs(
        term=term,
        name=name,
        body=body,
        idempotency_key=idempotency_key,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    term: str,
    name: str,
    *,
    client: AuthenticatedClient,
    body: MemberApproveReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | MemberApproveView | None:
    """Approve the item a plane sighted at one of its members, at the reviewed fingerprint

     Addressed by the root config term a running plane declares (`{term}`) and the member's name. The
    plane's own sighting of the member records the item it offers and reports its fingerprint, and
    approves nothing; this approves that item's trust key `<instance>/<name>/<item>` at that
    fingerprint, the same decision `POST /trust/approve` makes. The fingerprint must equal the item's
    current sighting: an item that changed since it was reviewed is 409 `reviewed_digest_stale`, and
    nothing changes. A member with no sighted item under the term is 404 `unknown_resource`; a name that
    names more than one sighted item key (two instances of the plane, or two items) is 409
    `state_conflict` (approve the key through `POST /trust/approve`). The decision is kept durably
    before the answer; every attempt is audited once, as `trust_approve` naming the key when the trust
    book decided, else as `member_approve`. `Idempotency-Key` makes the request replayable as on `POST
    /trust/approve`, the key binding the member the path names with the body: the same key and body for
    another member is 409 `idempotency_mismatch`. `x-busbar-trust-effect` classifies every answer:
    `applied`, `not_applied` or `unknown`.

    Args:
        term (str):
        name (str):
        idempotency_key (str | Unset):
        body (MemberApproveReq): `POST /{term}/{name}/approve`: the item fingerprint the operator
            reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | MemberApproveView
    """

    return (
        await asyncio_detailed(
            term=term,
            name=name,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
