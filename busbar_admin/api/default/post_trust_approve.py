from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.trust_key_req import TrustKeyReq
from ...models.trust_key_view import TrustKeyView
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
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/admin/trust/approve",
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
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | TrustKeyView | None:
    if response.status_code == 200:
        try:
            response_200 = TrustKeyView.from_dict(_decode_json(response.content))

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
    if response.status_code == 428:
        try:
            response_428 = Error.from_dict(_decode_json(response.content))

            return response_428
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
) -> Response[Error | TrustKeyView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | TrustKeyView]:
    """Approve one trust key at the digest the operator reviewed

     A counterparty is approved at the catalogue hash it last reported, which clears its quarantine; an
    item at the digest it was last sighted at. Both members of the body are required: `expected_digest`
    is the digest reviewed from `GET /trust` (omitted: 428 `reviewed_digest_required`; not current: 409
    `reviewed_digest_stale`, nothing changes). Approve is strict: `expected_digest` must equal the
    current `seen`, and `null` is valid only while the key was never sighted. The decision is kept
    durably before the answer and outlives a restart; every attempt is audited as `trust_approve` or
    `trust_revoke`, naming the key. `Idempotency-Key` (1..128 of `A-Z a-z 0-9 . _ : -`; it is echoed as
    the `operation` of the kept decision) makes the request replayable: the same key and bytes answer
    the original outcome with `idempotent-replayed: true` and never decide again; other bytes are 409
    `idempotency_mismatch`, a request still running 409 `idempotency_in_flight`. If a keyed write
    returns 503 with an unknown outcome, replay the same Idempotency-Key and identical request bytes to
    check the original receipt. Replay returns 200 when the decision is in force, 409
    `outcome_not_applied` when the store proves it never applied, or the original 503 while neither
    outcome can be proved. If this build cannot read the receipt, it returns 503. In that case, stop
    replaying the request and inspect the key with `GET /trust` before considering a new decision.
    Replay never makes a new decision. Never retry automatically with a new key. `x-busbar-trust-effect`
    classifies the effect of the decision: `applied`, `not_applied` or `unknown`.

    Args:
        idempotency_key (str | Unset):
        body (TrustKeyReq): `POST /trust/approve` and `/trust/revoke`: the trust key decided.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | TrustKeyView]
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
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | TrustKeyView | None:
    """Approve one trust key at the digest the operator reviewed

     A counterparty is approved at the catalogue hash it last reported, which clears its quarantine; an
    item at the digest it was last sighted at. Both members of the body are required: `expected_digest`
    is the digest reviewed from `GET /trust` (omitted: 428 `reviewed_digest_required`; not current: 409
    `reviewed_digest_stale`, nothing changes). Approve is strict: `expected_digest` must equal the
    current `seen`, and `null` is valid only while the key was never sighted. The decision is kept
    durably before the answer and outlives a restart; every attempt is audited as `trust_approve` or
    `trust_revoke`, naming the key. `Idempotency-Key` (1..128 of `A-Z a-z 0-9 . _ : -`; it is echoed as
    the `operation` of the kept decision) makes the request replayable: the same key and bytes answer
    the original outcome with `idempotent-replayed: true` and never decide again; other bytes are 409
    `idempotency_mismatch`, a request still running 409 `idempotency_in_flight`. If a keyed write
    returns 503 with an unknown outcome, replay the same Idempotency-Key and identical request bytes to
    check the original receipt. Replay returns 200 when the decision is in force, 409
    `outcome_not_applied` when the store proves it never applied, or the original 503 while neither
    outcome can be proved. If this build cannot read the receipt, it returns 503. In that case, stop
    replaying the request and inspect the key with `GET /trust` before considering a new decision.
    Replay never makes a new decision. Never retry automatically with a new key. `x-busbar-trust-effect`
    classifies the effect of the decision: `applied`, `not_applied` or `unknown`.

    Args:
        idempotency_key (str | Unset):
        body (TrustKeyReq): `POST /trust/approve` and `/trust/revoke`: the trust key decided.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | TrustKeyView
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | TrustKeyView]:
    """Approve one trust key at the digest the operator reviewed

     A counterparty is approved at the catalogue hash it last reported, which clears its quarantine; an
    item at the digest it was last sighted at. Both members of the body are required: `expected_digest`
    is the digest reviewed from `GET /trust` (omitted: 428 `reviewed_digest_required`; not current: 409
    `reviewed_digest_stale`, nothing changes). Approve is strict: `expected_digest` must equal the
    current `seen`, and `null` is valid only while the key was never sighted. The decision is kept
    durably before the answer and outlives a restart; every attempt is audited as `trust_approve` or
    `trust_revoke`, naming the key. `Idempotency-Key` (1..128 of `A-Z a-z 0-9 . _ : -`; it is echoed as
    the `operation` of the kept decision) makes the request replayable: the same key and bytes answer
    the original outcome with `idempotent-replayed: true` and never decide again; other bytes are 409
    `idempotency_mismatch`, a request still running 409 `idempotency_in_flight`. If a keyed write
    returns 503 with an unknown outcome, replay the same Idempotency-Key and identical request bytes to
    check the original receipt. Replay returns 200 when the decision is in force, 409
    `outcome_not_applied` when the store proves it never applied, or the original 503 while neither
    outcome can be proved. If this build cannot read the receipt, it returns 503. In that case, stop
    replaying the request and inspect the key with `GET /trust` before considering a new decision.
    Replay never makes a new decision. Never retry automatically with a new key. `x-busbar-trust-effect`
    classifies the effect of the decision: `applied`, `not_applied` or `unknown`.

    Args:
        idempotency_key (str | Unset):
        body (TrustKeyReq): `POST /trust/approve` and `/trust/revoke`: the trust key decided.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | TrustKeyView]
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
    body: TrustKeyReq,
    idempotency_key: str | Unset = UNSET,
) -> Error | TrustKeyView | None:
    """Approve one trust key at the digest the operator reviewed

     A counterparty is approved at the catalogue hash it last reported, which clears its quarantine; an
    item at the digest it was last sighted at. Both members of the body are required: `expected_digest`
    is the digest reviewed from `GET /trust` (omitted: 428 `reviewed_digest_required`; not current: 409
    `reviewed_digest_stale`, nothing changes). Approve is strict: `expected_digest` must equal the
    current `seen`, and `null` is valid only while the key was never sighted. The decision is kept
    durably before the answer and outlives a restart; every attempt is audited as `trust_approve` or
    `trust_revoke`, naming the key. `Idempotency-Key` (1..128 of `A-Z a-z 0-9 . _ : -`; it is echoed as
    the `operation` of the kept decision) makes the request replayable: the same key and bytes answer
    the original outcome with `idempotent-replayed: true` and never decide again; other bytes are 409
    `idempotency_mismatch`, a request still running 409 `idempotency_in_flight`. If a keyed write
    returns 503 with an unknown outcome, replay the same Idempotency-Key and identical request bytes to
    check the original receipt. Replay returns 200 when the decision is in force, 409
    `outcome_not_applied` when the store proves it never applied, or the original 503 while neither
    outcome can be proved. If this build cannot read the receipt, it returns 503. In that case, stop
    replaying the request and inspect the key with `GET /trust` before considering a new decision.
    Replay never makes a new decision. Never retry automatically with a new key. `x-busbar-trust-effect`
    classifies the effect of the decision: `applied`, `not_applied` or `unknown`.

    Args:
        idempotency_key (str | Unset):
        body (TrustKeyReq): `POST /trust/approve` and `/trust/revoke`: the trust key decided.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | TrustKeyView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
