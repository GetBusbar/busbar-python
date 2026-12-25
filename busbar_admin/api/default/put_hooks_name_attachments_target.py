from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.hook_attach_request import HookAttachRequest
from ...models.hook_view import HookView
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
    name: str,
    target: str,
    *,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    _defer_json: bool = False,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = _idempotency_key(idempotency_key)

    if not isinstance(name, str):
        raise TypeError("path parameter name must be a string")
    if name == "":
        raise ValueError("path parameter name must not be empty")
    _path_name = str.__str__(name)
    if not isinstance(target, str):
        raise TypeError("path parameter target must be a string")
    if target == "":
        raise ValueError("path parameter target must not be empty")
    _path_target = str.__str__(target)

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/admin/hooks/{name}/attachments/{target}".format(
            name=quote(_path_name, safe="").replace(".", "%2E"),
            target=quote(_path_target, safe="").replace(".", "%2E"),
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
    name: str,
    target: str,
    *,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    return _build_kwargs(
        name=name,
        target=target,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | HookView | None:
    if response.status_code == 200:
        try:
            response_200 = HookView.from_dict(_decode_json(response.content))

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | HookView]:
    return Response(
        status_code=HTTPStatus._value2member_map_.get(response.status_code, response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    target: str,
    *,
    client: AuthenticatedClient,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | HookView]:
    """Attach a hook at one attach point

     `target` is `<root term>` (every walk, under the fallback plane's root term), `<root term>.<set>`
    (one member set), a plane section, or `<section>.<instance>`, exactly as
    `HookView.attachments[].target` lists it. Attaching places the hook at `position` (`last` or a zero-
    based place) in that list; an attach that changes nothing, and a repeat, answer the same hook
    without a new generation. A hook defined in the base config file is refused (`base_defined`).
    Audited as `hook.attach` and `hook.detach`; config budget.

    Args:
        name (str):
        target (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (HookAttachRequest): The `PUT /hooks/{name}/attachments/{target}` body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | HookView]
    """

    kwargs = _get_kwargs(
        name=name,
        target=target,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client._request(kwargs)

    return _build_response(client=client, response=response)


def sync(
    name: str,
    target: str,
    *,
    client: AuthenticatedClient,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | HookView | None:
    """Attach a hook at one attach point

     `target` is `<root term>` (every walk, under the fallback plane's root term), `<root term>.<set>`
    (one member set), a plane section, or `<section>.<instance>`, exactly as
    `HookView.attachments[].target` lists it. Attaching places the hook at `position` (`last` or a zero-
    based place) in that list; an attach that changes nothing, and a repeat, answer the same hook
    without a new generation. A hook defined in the base config file is refused (`base_defined`).
    Audited as `hook.attach` and `hook.detach`; config budget.

    Args:
        name (str):
        target (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (HookAttachRequest): The `PUT /hooks/{name}/attachments/{target}` body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | HookView
    """

    return sync_detailed(
        name=name,
        target=target,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    name: str,
    target: str,
    *,
    client: AuthenticatedClient,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | HookView]:
    """Attach a hook at one attach point

     `target` is `<root term>` (every walk, under the fallback plane's root term), `<root term>.<set>`
    (one member set), a plane section, or `<section>.<instance>`, exactly as
    `HookView.attachments[].target` lists it. Attaching places the hook at `position` (`last` or a zero-
    based place) in that list; an attach that changes nothing, and a repeat, answer the same hook
    without a new generation. A hook defined in the base config file is refused (`base_defined`).
    Audited as `hook.attach` and `hook.detach`; config budget.

    Args:
        name (str):
        target (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (HookAttachRequest): The `PUT /hooks/{name}/attachments/{target}` body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Response[Error | HookView]
    """

    kwargs = _build_kwargs(
        name=name,
        target=target,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        _defer_json=True,
    )

    response = await client._async_request(kwargs)

    return await _build_response_async(_build_response, client=client, response=response)


async def asyncio(
    name: str,
    target: str,
    *,
    client: AuthenticatedClient,
    body: HookAttachRequest,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | HookView | None:
    """Attach a hook at one attach point

     `target` is `<root term>` (every walk, under the fallback plane's root term), `<root term>.<set>`
    (one member set), a plane section, or `<section>.<instance>`, exactly as
    `HookView.attachments[].target` lists it. Attaching places the hook at `position` (`last` or a zero-
    based place) in that list; an attach that changes nothing, and a repeat, answer the same hook
    without a new generation. A hook defined in the base config file is refused (`base_defined`).
    Audited as `hook.attach` and `hook.detach`; config budget.

    Args:
        name (str):
        target (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        body (HookAttachRequest): The `PUT /hooks/{name}/attachments/{target}` body.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code whose body cannot be parsed by the default response parser, or a documented error status (4xx/5xx) whose body cannot be parsed, and Client.raise_on_unexpected_status is True. Undocumented status codes with parseable default error bodies return the parsed error model.
        httpx2.TimeoutException: If a connect, read, write, or pool timeout is exceeded.
        ValueError | KeyError | TypeError: If a documented 2xx/3xx response body cannot be parsed, even when Client.raise_on_unexpected_status is True. The raised exception carries status_code and content attributes with the raw response status and bytes.

    Returns:
        Error | HookView
    """

    return (
        await asyncio_detailed(
            name=name,
            target=target,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
