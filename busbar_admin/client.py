import asyncio
import logging
import math
import ssl
import warnings
from _thread import RLock
from collections.abc import AsyncGenerator, Generator
from contextlib import asynccontextmanager, contextmanager
from datetime import timedelta
from itertools import count
from time import perf_counter
from typing import Any, TypeVar
from weakref import ReferenceType, ref

import httpx2
from attrs import define, evolve, field

from .types import _DeferredJSONBody, _encode_json, _is_large_json_payload

logger = logging.getLogger(__name__)


_ClientT = TypeVar("_ClientT", bound="Client | AuthenticatedClient")

_DEFAULT_MAX_RESPONSE_BYTES = 64 * 1024 * 1024


def _validate_response_limit(instance: Any, attribute: Any, value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise ValueError("max_response_bytes must be a positive integer")


@define
class _ResponseBudget:
    remaining: int
    stream_success: bool = False
    streaming_final: bool = False
    active: bool = True


_RESPONSE_BUDGET = "busbar.response_budget"
_RESPONSE_COUNTED = "busbar.response_counted"


def _limit_intermediate_response(response: httpx2.Response, budget: _ResponseBudget) -> None:
    if not budget.active or response.extensions.get(_RESPONSE_COUNTED) is budget:
        return
    if response.is_stream_consumed:
        _consume_response_bytes(budget, len(response.content))
        response.extensions[_RESPONSE_COUNTED] = budget


def _wrap_stream_response_budget(response: httpx2.Response, budget: _ResponseBudget) -> None:
    # Charge decoded bytes as callers (including custom auth flows) read an
    # intermediate HTTP 200 response, stopping once the final SSE stream begins.
    orig_iter_bytes = response.iter_bytes
    orig_aiter_bytes = response.aiter_bytes

    def bounded_iter_bytes(chunk_size: int | None = None):
        already_counted = response.extensions.get(_RESPONSE_COUNTED) is budget
        counted_now = False
        for chunk in orig_iter_bytes(chunk_size=chunk_size):
            if not already_counted and budget.active and not budget.streaming_final:
                _consume_response_bytes(budget, len(chunk))
                counted_now = True
            yield chunk
        if counted_now:
            response.extensions[_RESPONSE_COUNTED] = budget

    async def bounded_aiter_bytes(chunk_size: int | None = None):
        already_counted = response.extensions.get(_RESPONSE_COUNTED) is budget
        counted_now = False
        async for chunk in orig_aiter_bytes(chunk_size=chunk_size):
            if not already_counted and budget.active and not budget.streaming_final:
                _consume_response_bytes(budget, len(chunk))
                counted_now = True
            yield chunk
        if counted_now:
            response.extensions[_RESPONSE_COUNTED] = budget

    response.iter_bytes = bounded_iter_bytes  # type: ignore[method-assign]
    response.aiter_bytes = bounded_aiter_bytes  # type: ignore[method-assign]


class _BudgetAuth(httpx2.Auth):
    def __init__(self, delegate: httpx2.Auth | None, budget: _ResponseBudget) -> None:
        self.delegate = delegate
        self.budget = budget

    def _auth(self, request: httpx2.Request) -> httpx2.Auth:
        if self.delegate is not None:
            return self.delegate
        url = request.url
        return httpx2.BasicAuth(url.username, url.password)

    def sync_auth_flow(self, request: httpx2.Request) -> Generator[httpx2.Request, httpx2.Response, None]:
        if self.delegate is None and not (request.url.username or request.url.password):
            # No auth to run: the base `httpx2.Auth` flow sends the request once and ends.
            request.extensions[_RESPONSE_BUDGET] = self.budget
            yield request
            return
        flow = self._auth(request).sync_auth_flow(request)
        try:
            request = next(flow)
            while True:
                request.extensions[_RESPONSE_BUDGET] = self.budget
                response = yield request
                try:
                    request = flow.send(response)
                except StopIteration:
                    return
                _limit_intermediate_response(response, self.budget)
        finally:
            flow.close()

    async def async_auth_flow(self, request: httpx2.Request) -> AsyncGenerator[httpx2.Request, httpx2.Response]:
        if self.delegate is None and not (request.url.username or request.url.password):
            request.extensions[_RESPONSE_BUDGET] = self.budget
            yield request
            return
        flow = self._auth(request).async_auth_flow(request)
        try:
            request = await anext(flow)
            while True:
                request.extensions[_RESPONSE_BUDGET] = self.budget
                response = yield request
                try:
                    request = await flow.asend(response)
                except StopAsyncIteration:
                    return
                _limit_intermediate_response(response, self.budget)
        finally:
            await flow.aclose()


def _response_budget(response: httpx2.Response) -> _ResponseBudget | None:
    budget = response.request.extensions.get(_RESPONSE_BUDGET)
    if budget is None or not budget.active or response.extensions.get(_RESPONSE_COUNTED) is budget:
        return None
    if budget.stream_success and response.status_code == 200:
        return None
    return budget


def _consume_response_bytes(budget: _ResponseBudget, size: int) -> None:
    if size > budget.remaining:
        raise ValueError("Admin response exceeds configured size limit")
    budget.remaining -= size


def _require_private_attribute(obj, name):
    try:
        return getattr(obj, name)
    except AttributeError as exc:
        raise RuntimeError(f"Unsupported httpx2 version: missing private attribute {name}") from exc


# A streaming response only acquires _content when buffered.
_HAS_RESPONSE_CONTENT_CACHE = hasattr(httpx2.Response(200, content=b""), "_content")


def _check_response_content_cache(response: httpx2.Response) -> None:
    if response.is_stream_consumed:
        _require_private_attribute(response, "_content")
    elif not _HAS_RESPONSE_CONTENT_CACHE:
        raise RuntimeError("Unsupported httpx2 version: missing private attribute _content")


def _limit_response(response: httpx2.Response) -> None:
    budget = _response_budget(response)
    if budget is None:
        return
    _check_response_content_cache(response)
    if response.is_stream_consumed:
        _consume_response_bytes(budget, len(response.content))
    else:
        first = None
        buf = bytearray()
        chunks = response.iter_bytes()
        try:
            for chunk in chunks:
                _consume_response_bytes(budget, len(chunk))
                if first is None:
                    first = bytes(chunk)
                    continue
                if not buf:
                    buf.extend(first)
                buf.extend(chunk)
        except BaseException as exc:
            try:
                response.close()
            except Exception as close_err:
                if exc.__cause__ is None:
                    exc.__cause__ = close_err
            try:
                chunks.close()
            except Exception as close_err:
                if exc.__cause__ is None:
                    exc.__cause__ = close_err
            raise
        else:
            chunks.close()
        # Populate HTTPX's read cache after bounded decoding, before its redirect/auth readers run.
        response._content = bytes(buf) if buf else (first or b"")
    response.extensions[_RESPONSE_COUNTED] = budget


async def _limit_async_response(response: httpx2.Response) -> None:
    budget = _response_budget(response)
    if budget is None:
        return
    _check_response_content_cache(response)
    if response.is_stream_consumed:
        _consume_response_bytes(budget, len(response.content))
    else:
        first = None
        buf = bytearray()
        chunks = response.aiter_bytes()
        try:
            async for chunk in chunks:
                _consume_response_bytes(budget, len(chunk))
                if first is None:
                    first = bytes(chunk)
                    continue
                if not buf:
                    buf.extend(first)
                buf.extend(chunk)
        except BaseException as exc:
            try:
                await chunks.aclose()
            except Exception as close_err:
                if exc.__cause__ is None:
                    exc.__cause__ = close_err
            raise
        else:
            await chunks.aclose()
        # Match the sync reader without decoding compressed content a second time.
        response._content = bytes(buf) if buf else (first or b"")
    response.extensions[_RESPONSE_COUNTED] = budget


def _origin(url: httpx2.URL) -> tuple[str, str, int | None]:
    port = url.port if url.port is not None else {"http": 80, "https": 443}.get(url.scheme)
    return url.scheme, url.host, port


_CREDENTIAL_HEADER_NAMES = frozenset({"authorization", "x-admin-token"})


def _validate_credential_headers(headers: dict[str, str]) -> None:
    # Caller-supplied credential headers get the SDK auth header's checks so malformed
    # values never reach transport error messages.
    for key, value in headers.items():
        name = key.decode("latin-1") if isinstance(key, bytes) else key
        if not isinstance(name, str) or name.lower() not in _CREDENTIAL_HEADER_NAMES:
            continue
        text = value.decode("latin-1") if isinstance(value, bytes) else value
        if not isinstance(text, str) or not (text.isascii() and text.isprintable()) or text != text.strip(" "):
            raise ValueError("Credential headers must be printable ASCII without surrounding whitespace")


# Entry order must be comparable across guards when replacements share a transport.
_ENTRY_ORDER = count(1)


class _EntryObserver:
    """Observe HTTPX2 entering a shared transport before its client is attached."""

    def __init__(self, transport, name):
        self.original = getattr(transport, name)
        self.override = vars(transport).get(name)
        self.order = 0
        self.users = 0

    @classmethod
    def acquire(cls, transport, name):
        # HTTPX2 invokes the instance method explicitly. Scope the observer
        # to this transport, and restore any instance override on last exit.
        with _TRANSPORT_LOCK:
            observer = getattr(transport, name)
            if not isinstance(observer, cls):
                observer = cls(transport, name)
                vars(transport)[name] = observer
            observer.users += 1
            return observer

    def release(self, transport, name):
        with _TRANSPORT_LOCK:
            self.users -= 1
            attrs = vars(transport)
            if not self.users and attrs.get(name) is self:
                if self.override is None:
                    del attrs[name]
                else:
                    attrs[name] = self.override

    def __call__(self):
        result = self.original()
        self.order = next(_ENTRY_ORDER)
        return result


class _AsyncEntryObserver(_EntryObserver):
    async def __call__(self):
        result = await self.original()
        self.order = next(_ENTRY_ORDER)
        return result


@define
class _DeferredExit:
    args: tuple[Any, Any, Any]
    slot: "_TransportClose"
    order: int
    lock: RLock
    displaced: dict
    closing: set
    client: httpx2.Client | httpx2.AsyncClient

    def complete(self) -> None:
        self.slot.transport._leave_entry()
        self.slot.completed = True
        with self.lock:
            shutdown = self.displaced.get(self.client)
            if shutdown is not None and self.client not in self.closing:
                shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self.displaced[self.client]


class _TransportGuard:
    _enter_method = "__enter__"

    def __init__(self, transport, client, header_name: str | None, *, managed: bool):
        self.transport = transport
        self.origin = _origin(client.base_url)
        self._owner = ref(client)
        self.header_name = header_name
        self.managed = managed
        self._entry_count = 0
        # An unobserved caller entry predates the first guarded entry. HTTPX2
        # calls transport.__enter__ directly, so subsequent raw entries can be
        # timestamped while a context is outstanding.
        enter = getattr(transport, self._enter_method, None)
        self._entry_order = enter.order if isinstance(enter, _EntryObserver) else 0
        self._observer = None
        self._retry_state: tuple[RLock, dict] | None = None
        self._pending_exits: list[_DeferredExit] = []
        self._accepting_exits = True
        self._closed = False

    def _stop_transfers(self) -> None:
        # Linearize transfer against the start of drain. Never hold this lock
        # across user transport callbacks or while acquiring a client lock.
        with _TRANSPORT_LOCK:
            self._accepting_exits = False

    def _begin_close(self) -> bool:
        with _TRANSPORT_LOCK:
            self._stop_transfers()
            self._retry_state = None
            self._stop_observing()
            # A replacement can close just before transfer. The original
            # guard still owns the exit and will run it in place.
            enter = getattr(self.transport, self._enter_method, None)
            if not self._pending_exits and isinstance(enter, _EntryObserver):
                self._closed = True
            return not self._closed

    def _enter_transport(self):
        enter = getattr(self.transport, self._enter_method)
        return enter.original() if isinstance(enter, _EntryObserver) else enter()

    def _reserve_entry(self) -> None:
        # HTTPX2's inherited exit closes the transport too. Protect it from
        # a replacement's close even before the first mount has entered.
        if self._entry_count or self._observer is not None or not hasattr(self.transport, "__dict__"):
            return
        observer = _AsyncEntryObserver if self._enter_method == "__aenter__" else _EntryObserver
        self._observer = observer.acquire(self.transport, self._enter_method)

    @contextmanager
    def _track_entry(self):
        self._reserve_entry()
        try:
            yield
        except BaseException:
            if not self._entry_count:
                self._stop_observing()
            raise
        if not self._entry_count:
            self._entry_order = next(_ENTRY_ORDER)
        self._entry_count += 1

    def _stop_observing(self) -> None:
        if self._observer is not None:
            self._observer.release(self.transport, self._enter_method)
            self._observer = None

    def _leave_entry(self) -> None:
        if self._entry_count:
            self._entry_count -= 1
        if not self._entry_count:
            self._stop_observing()
            self._retry_state = None

    def _prepare_caller_exit(self) -> None:
        # For a context entered before wrapping we only learn its slot counts
        # when HTTPX2 starts exiting the primary transport.
        owner = self._owner()
        if owner is not None and owner.is_closed and owner._transport is self and not self._entry_count:
            for guard in (self, *owner._mounts.values()):
                if isinstance(guard, _TransportGuard):
                    guard._entry_count += 1

    def _retry_caller_exit(self, args) -> None:
        owner = self._owner()
        if owner is None or not owner.is_closed:
            return
        # HTTPX2 stops at the first error. Retry the remaining shared slots
        # with their inherited stacks intact, without taking ownership of
        # unrelated caller transports or repeating completed aliases.
        guards = [g for g in (owner._transport, *owner._mounts.values()) if isinstance(g, _TransportGuard)]
        remaining = {}
        exclude = []
        retry_state = None
        for guard in guards:
            # HTTPX2 will not visit later mounts. Stop transfers before
            # deciding whether this guard has any inherited exits to retry.
            guard._stop_transfers()
            if guard._retry_state is not None and guard._entry_count:
                retry_state = guard._retry_state
                remaining[id(guard)] = guard._entry_count
            else:
                guard._stop_observing()
                exclude.append(guard.transport)
        if retry_state is None:
            return
        lock, displaced = retry_state
        with lock:
            shutdown = _ClientShutdown(owner, exit_args=args, entered_counts=remaining, exclude=tuple(exclude))
            shutdown.client_close_attempted = True
            displaced[owner] = shutdown

    @contextmanager
    def _track_exit(self, args, slot):
        self._stop_transfers()
        if slot is None:
            self._prepare_caller_exit()
        try:
            yield
        except BaseException:
            if not self._entry_count:
                # The caller slot succeeded before an older deferred exit failed.
                self._return_pending_exits()
            if slot is None:
                # A direct HTTPX2 exit can also use guards created by another SDK.
                # SDK shutdown and partial entry unwind pass an explicit slot.
                self._retry_caller_exit(args)
            raise

    def _complete_entry(self, slot) -> None:
        if slot is not None:
            slot.completed = True
        self._leave_entry()

    def _return_pending_exits(self) -> None:
        self._retry_state = None
        newer = None
        while self._pending_exits:
            slot = self._pending_exits.pop().slot
            slot.retry_after = newer
            slot.retry_order = len(self._pending_exits)
            slot.deferred = False
            newer = slot

    def _return_unfinished_exits(self) -> None:
        # Plain close has no caller context to retry.
        owner = self._owner()
        mounts = owner._mounts.values() if owner is not None else ()
        for guard in (self, *mounts):
            if isinstance(guard, _TransportGuard):
                # HTTPX2 will never visit later mounts after a failed close.
                guard._stop_transfers()
                guard._return_pending_exits()

    def check_request(self, request: httpx2.Request) -> None:
        if not self.managed:
            return
        if not self.origin[1] or _origin(request.url) == self.origin:
            return
        if self.header_name is not None:
            request.headers.pop(self.header_name, None)
        request.headers.pop("Authorization", None)
        request.headers.pop("x-admin-token", None)
        request.headers.pop("Cookie", None)
        request.headers.pop("Proxy-Authorization", None)
        # Redirect requests reuse the stream without retaining Request.content.
        # ByteStream is replayable. Other streams cannot be proven empty here.
        if type(request.stream) is not httpx2.ByteStream or any(request.stream):
            raise ValueError("Cannot send an admin request body across origins")


class _SyncTransport(_TransportGuard, httpx2.BaseTransport):
    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        self.check_request(request)
        started = perf_counter()
        response = self.transport.handle_request(request)
        response.request = request
        budget = request.extensions.get(_RESPONSE_BUDGET)
        if (
            budget is not None
            and budget.active
            and budget.stream_success
            and not budget.streaming_final
            and response.status_code == 200
            and not response.is_stream_consumed
        ):
            _wrap_stream_response_budget(response, budget)
        try:
            _limit_response(response)
        except BaseException as exc:
            try:
                response.close()
            except Exception as close_err:
                if exc.__cause__ is None:
                    exc.__cause__ = close_err
            raise
        if response.is_closed:
            response.elapsed = timedelta(seconds=perf_counter() - started)
        return response

    def __enter__(self):
        with self._track_entry():
            self._enter_transport()
        return self

    def _drain_exits(self, order: int = 0) -> None:
        while self._pending_exits and self._pending_exits[-1].order >= order:
            self.transport.__exit__(*self._pending_exits[-1].args)
            self._pending_exits.pop().complete()

    def __exit__(self, *args):
        return self._exit(args)

    def _exit(self, args, slot=None):
        with self._track_exit(args, slot):
            self._drain_exits(self._entry_order)
            result = self.transport.__exit__(*args)
            self._complete_entry(slot)
            if not self._entry_count:
                self._drain_exits()
            return result

    def close(self) -> None:
        if not self._begin_close():
            return
        try:
            if self._pending_exits:
                self._drain_exits()
            else:
                self.transport.close()
            self._closed = True
        except BaseException:
            self._return_unfinished_exits()
            raise


class _AsyncTransport(_TransportGuard, httpx2.AsyncBaseTransport):
    _enter_method = "__aenter__"

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        self.check_request(request)
        started = perf_counter()
        response = await self.transport.handle_async_request(request)
        response.request = request
        budget = request.extensions.get(_RESPONSE_BUDGET)
        if (
            budget is not None
            and budget.active
            and budget.stream_success
            and not budget.streaming_final
            and response.status_code == 200
            and not response.is_stream_consumed
        ):
            _wrap_stream_response_budget(response, budget)
        try:
            await _limit_async_response(response)
        except BaseException as exc:
            try:
                await response.aclose()
            except Exception as close_err:
                if exc.__cause__ is None:
                    exc.__cause__ = close_err
            raise
        if response.is_closed:
            response.elapsed = timedelta(seconds=perf_counter() - started)
        return response

    async def __aenter__(self):
        with self._track_entry():
            await self._enter_transport()
        return self

    async def _drain_exits(self, order: int = 0) -> None:
        while self._pending_exits and self._pending_exits[-1].order >= order:
            await self.transport.__aexit__(*self._pending_exits[-1].args)
            self._pending_exits.pop().complete()

    async def __aexit__(self, *args):
        return await self._exit(args)

    async def _exit(self, args, slot=None):
        with self._track_exit(args, slot):
            await self._drain_exits(self._entry_order)
            result = await self.transport.__aexit__(*args)
            self._complete_entry(slot)
            if not self._entry_count:
                await self._drain_exits()
            return result

    async def aclose(self) -> None:
        if not self._begin_close():
            return
        try:
            if self._pending_exits:
                await self._drain_exits()
            else:
                await self.transport.aclose()
            self._closed = True
        except BaseException:
            self._return_unfinished_exits()
            raise


# Finalizing an abandoned stream can re-enter transport cleanup on this thread.
_TRANSPORT_LOCK = RLock()
_PENDING_CLOSES: set[asyncio.Task] = set()


def _wrap_transports(client, wrapper_type, *, managed=False, header_name=None):
    # The HTTPX2 dispatch table includes explicit mounts and proxy transports.
    # Wrap in place so their selection rules and the attached client's identity stay intact.
    with _TRANSPORT_LOCK:
        wrappers = {}

        def wrap(transport):
            if transport is None or isinstance(transport, wrapper_type):
                return transport
            key = id(transport)
            if key not in wrappers:
                wrappers[key] = wrapper_type(transport, client, header_name, managed=managed)
            return wrappers[key]

        primary = _require_private_attribute(client, "_transport")
        mounts = _require_private_attribute(client, "_mounts")
        client._transport = wrap(primary)
        client._mounts = {pattern: wrap(transport) for pattern, transport in mounts.items()}


@contextmanager
def _reserve_mount_entries(client):
    # A primary entry callback can close a replacement sharing a later mount.
    # Reserve its exit now, but only count entries that HTTPX2 completes.
    mounts = tuple((getattr(client, "_mounts", None) or {}).values())
    try:
        for guard in mounts:
            if isinstance(guard, _TransportGuard):
                guard._reserve_entry()
        yield
    finally:
        # Entry may fail before HTTPX2 reaches every mount.
        for guard in mounts:
            if isinstance(guard, _TransportGuard) and not guard._entry_count:
                guard._stop_observing()


def _configured_transports(args):
    return (args.get("transport"), *(args.get("mounts") or {}).values())


def _detach_shared_transports(client, args, empty_transport):
    # An unpublished client owns only the transports HTTPX2 constructed for it.
    shared = _configured_transports(args)
    primary = _require_private_attribute(client, "_transport")
    mounts = _require_private_attribute(client, "_mounts")
    if any(primary.transport is transport for transport in shared):
        client._transport = empty_transport()
    client._mounts = {
        pattern: wrapper
        for pattern, wrapper in mounts.items()
        if wrapper is None or not any(wrapper.transport is transport for transport in shared)
    }


def _underlying_transports(client) -> tuple[Any, ...]:
    if client is None:
        return ()
    primary = getattr(client, "_transport", None)
    mounts = getattr(client, "_mounts", None) or {}
    raw = []
    for transport in (primary, *mounts.values()):
        if transport is None:
            continue
        raw.append(transport.transport if isinstance(transport, _TransportGuard) else transport)
    return tuple(raw)


def _check_request_during_entry(client, entering) -> None:
    # A replacement can share the entering client's transport through any mount.
    transports = _underlying_transports(entering)
    if client is entering or any(_transport_excluded(t, transports) for t in _underlying_transports(client)):
        raise RuntimeError("Cannot send a request while the client context is entering")


def _check_context_entry(client, configured, active_requests) -> None:
    if not active_requests:
        return
    # Check configured transports before lazy publication, then the actual
    # dispatch table under the same lock used to register requests.
    transports = _underlying_transports(client) if client is not None else _configured_transports(configured)
    for other, tokens in active_requests.copy().items():
        if tokens and (
            other is client or any(_transport_excluded(t, transports) for t in _underlying_transports(other))
        ):
            raise RuntimeError("Cannot enter a client context while requests are active")


def _handoff_inherited_exit(active, transport) -> bool:
    # A base HTTPX2 exit only closes. Release its reservation atomically
    # with checking the replacement, so _begin_close cannot skip the same
    # close that the original is handing off.
    with _TRANSPORT_LOCK:
        if active.is_closed:
            return False
        if isinstance(transport, _TransportGuard):
            transport._leave_entry()
        return True


def _transfer_exit(active, transport, args, slot, lock, displaced, closing, client) -> bool:
    with _TRANSPORT_LOCK:
        # The replacement must remain usable. Move this context slot (including its
        # exception) to the guard that will eventually release the shared transport.
        for target in (active._transport, *active._mounts.values()):
            if isinstance(target, _TransportGuard) and target.transport is transport.transport:
                if not target._accepting_exits:
                    return False
                if target is not transport:
                    target._pending_exits.extend(transport._pending_exits)
                    transport._pending_exits.clear()
                # Keep the retry destination through the caller's own exit, even
                # when the last inherited exit has already completed.
                target._retry_state = (lock, displaced)
                slot.deferred = True
                target._pending_exits.append(
                    _DeferredExit(args, slot, transport._entry_order, lock, displaced, closing, client)
                )
                target._pending_exits.sort(key=lambda pending: pending.order)
                return True
    return False


def _transport_excluded(transport: Any, excluded: tuple[Any, ...]) -> bool:
    if not excluded:
        return False
    raw = transport.transport if isinstance(transport, _TransportGuard) else transport
    return any(raw is target for target in excluded)


_DEFERRED_TRANSPORT_CLOSE = object()


class _TransportClose:
    def __init__(self, transport, *, skip_close: bool = False, claim_close=None):
        self.transport = transport
        self.skip_close = skip_close
        self.claim_close = claim_close
        self.attempted = skip_close
        self.completed = skip_close
        self.deferred = False
        self.retry_after: _TransportClose | None = None
        self.retry_order = 0

    def _claim(self, exit_args=None):
        if self.skip_close or self.deferred or self.completed:
            return None
        # A second failure must not let an older context pop the same transport.
        if self.retry_after is not None and not self.retry_after.completed:
            return None
        if self.claim_close is None:
            return lambda closed=False: None
        release = self.claim_close(self.transport, exit_args, self)
        if release is None:
            self.skip_close = True
            self.attempted = True
            self.completed = True
            return None
        if release is _DEFERRED_TRANSPORT_CLOSE:
            return None
        return release

    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        raise RuntimeError("Cannot send request on a closing httpx client")

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        raise RuntimeError("Cannot send request on a closing httpx client")

    def close(self) -> None:
        if not self.attempted:
            release = self._claim()
            if release is None:
                return
            self.attempted = True
            closed = False
            try:
                self.transport.close()
                self.completed = True
                closed = True
            finally:
                release(closed)

    async def aclose(self) -> None:
        if not self.attempted:
            release = self._claim()
            if release is None:
                return
            self.attempted = True
            closed = False
            try:
                await self.transport.aclose()
                self.completed = True
                closed = True
            finally:
                release(closed)

    def __exit__(self, *args) -> None:
        if not self.attempted:
            release = self._claim(args)
            if release is None:
                return
            self.attempted = True
            closed = False
            try:
                if isinstance(self.transport, _SyncTransport):
                    self.transport._exit(args, self)
                else:
                    self.transport.__exit__(*args)
                self.completed = True
                closed = True
            finally:
                release(closed)

    async def __aexit__(self, *args) -> None:
        if not self.attempted:
            release = self._claim(args)
            if release is None:
                return
            self.attempted = True
            closed = False
            try:
                if isinstance(self.transport, _AsyncTransport):
                    await self.transport._exit(args, self)
                else:
                    await self.transport.__aexit__(*args)
                self.completed = True
                closed = True
            finally:
                release(closed)


class _ClientShutdown:
    def __init__(
        self,
        client,
        *,
        exclude: tuple[Any, ...] = (),
        exit_args: tuple[Any, Any, Any] | None = None,
        entered_counts: dict[int, int] | None = None,
    ):
        self.client = client
        self.client_close_attempted = False
        self.client_closed = False
        self.from_exit = exit_args is not None
        self.exit_args: tuple[Any, Any, Any] | None = exit_args
        self._full_exit = exit_args is not None and entered_counts is None
        self.transports: dict[int, _TransportClose] = {}
        self.primary = getattr(client, "_transport", None)
        self.mounts = getattr(client, "_mounts", None)
        self.exit_primary = (
            _TransportClose(self.primary, skip_close=_transport_excluded(self.primary, exclude))
            if self.primary is not None
            else None
        )
        self.exit_mounts = (
            {
                pattern: (
                    _TransportClose(transport, skip_close=_transport_excluded(transport, exclude))
                    if transport is not None
                    else None
                )
                for pattern, transport in self.mounts.items()
            }
            if self.mounts is not None
            else None
        )
        if entered_counts is not None:
            self.exit_slots: list[_TransportClose] = []
            seen_wrappers: set[int] = set()
            for transport in (self.primary, *(self.mounts or {}).values()):
                if transport is None or id(transport) in seen_wrappers:
                    continue
                seen_wrappers.add(id(transport))
                count = entered_counts.get(id(transport), 0)
                if count > 0:
                    skip = _transport_excluded(transport, exclude)
                    for _ in range(count):
                        self.exit_slots.append(_TransportClose(transport, skip_close=skip))
        else:
            self.exit_slots = [
                close for close in (self.exit_primary, *(self.exit_mounts or {}).values()) if close is not None
            ]
        for transport in (self.primary, *(self.mounts or {}).values()):
            if transport is not None and id(transport) not in self.transports:
                self.transports[id(transport)] = _TransportClose(
                    transport, skip_close=_transport_excluded(transport, exclude)
                )

    def _sync_exit_completion(self) -> None:
        # Mark a unique transport completed for subsequent close()/aclose() calls
        # only once every aliased context slot for that transport has exited.
        slots_by_id: dict[int, list[_TransportClose]] = {}
        for slot in self.exit_slots:
            slots_by_id.setdefault(id(slot.transport), []).append(slot)
        for tid, close in self.transports.items():
            slots = slots_by_id.get(tid)
            if slots and all(slot.completed for slot in slots):
                close.completed = True

    @property
    def completed(self) -> bool:
        if not self.transports:
            return self.client_closed
        return all(close.completed for close in self.transports.values())

    @contextmanager
    def _track_client_close(self, *, for_exit: bool = False, skip_plain_ids: set[int] = set()):
        # HTTPX2 marks itself closed before visiting its transports. Record each
        # successful close as it happens; context exits track every slot so
        # aliased transports receive one __exit__/__aexit__ per __enter__/__aenter__.
        def plain_wrapper(transport: Any) -> Any:
            if transport is None:
                return None
            if id(transport) in skip_plain_ids:
                return _TransportClose(transport, skip_close=True)
            return self.transports.get(id(transport))

        if self.primary is not None:
            self.client._transport = self.exit_primary if for_exit else plain_wrapper(self.primary)
        if self.mounts is not None:
            self.client._mounts = (
                dict(self.exit_mounts)
                if for_exit
                else {pattern: plain_wrapper(transport) for pattern, transport in self.mounts.items()}
            )
        try:
            yield
        finally:
            if self.primary is not None:
                self.client._transport = self.primary
            if self.mounts is not None:
                self.client._mounts = self.mounts
            if for_exit:
                self._sync_exit_completion()

    def _apply_exclusions(self, exclude: tuple[Any, ...], claim_close=None) -> None:
        for close in (*self.transports.values(), *self.exit_slots):
            if claim_close is not None:
                close.claim_close = claim_close
            if exclude and _transport_excluded(close.transport, exclude):
                close.skip_close = True
                close.attempted = True
                close.completed = True

    def _pending_transports(self, *, for_exit: bool = False):
        targets = self.exit_slots if for_exit else self.transports.values()
        for close in targets:
            if not close.completed:
                close.attempted = False
                yield close

    @staticmethod
    def _has_custom_exit(transport: Any, *, asynchronous: bool) -> bool:
        raw = transport.transport if isinstance(transport, _TransportGuard) else transport
        if asynchronous:
            return type(raw).__aexit__ is not httpx2.AsyncBaseTransport.__aexit__
        return type(raw).__exit__ is not httpx2.BaseTransport.__exit__

    def _retry_targets(self, *, asynchronous: bool):
        targets: list[tuple[bool, _TransportClose]] = []
        slots_by_id: dict[int, list[_TransportClose]] = {}
        for slot in self.exit_slots:
            slots_by_id.setdefault(id(slot.transport), []).append(slot)
        for tid, close in self.transports.items():
            if close.completed:
                continue
            if self.from_exit and self._has_custom_exit(close.transport, asynchronous=asynchronous):
                pending_slots = [slot for slot in slots_by_id.get(tid, ()) if not slot.completed]
                if pending_slots:
                    for slot in sorted(pending_slots, key=lambda slot: slot.retry_order, reverse=True):
                        slot.attempted = False
                        targets.append((True, slot))
                    continue
            close.attempted = False
            targets.append((False, close))
        return targets

    def close(self, *, exit_args=None, exclude: tuple[Any, ...] = (), claim_close=None) -> None:
        self._apply_exclusions(exclude, claim_close=claim_close)
        if exit_args is not None:
            self.from_exit = True
            self.exit_args = exit_args
        effective_exit_args = (
            exit_args
            if exit_args is not None
            else (self.exit_args if not self.client_close_attempted and self._full_exit else None)
        )
        for_exit = effective_exit_args is not None
        pending = (
            [(True, close) for close in self._pending_transports(for_exit=True)]
            if for_exit
            else self._retry_targets(asynchronous=False)
        )
        skip_plain_ids = {id(close.transport) for use_exit, close in pending if use_exit}
        first_error = None
        if not self.client_close_attempted or not self.transports:
            self.client_close_attempted = True
            try:
                with self._track_client_close(for_exit=for_exit, skip_plain_ids=skip_plain_ids):
                    if effective_exit_args is None:
                        self.client.close()
                    else:
                        self.client.__exit__(*effective_exit_args)
                self.client_closed = True
            except Exception as exc:
                first_error = exc
        retry_exit_args = (
            effective_exit_args if effective_exit_args is not None else (self.exit_args or (None, None, None))
        )
        for use_exit, close in pending:
            try:
                if use_exit:
                    close.__exit__(*retry_exit_args)
                else:
                    close.close()
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if for_exit or self.from_exit:
            self._sync_exit_completion()
        if self.completed:
            self.exit_args = None
        if first_error is not None:
            raise first_error

    async def aclose(self, *, exit_args=None, exclude: tuple[Any, ...] = (), claim_close=None) -> None:
        self._apply_exclusions(exclude, claim_close=claim_close)
        if exit_args is not None:
            self.from_exit = True
            self.exit_args = exit_args
        effective_exit_args = (
            exit_args
            if exit_args is not None
            else (self.exit_args if not self.client_close_attempted and self._full_exit else None)
        )
        for_exit = effective_exit_args is not None
        pending = (
            [(True, close) for close in self._pending_transports(for_exit=True)]
            if for_exit
            else self._retry_targets(asynchronous=True)
        )
        skip_plain_ids = {id(close.transport) for use_exit, close in pending if use_exit}
        first_error = None
        if not self.client_close_attempted or not self.transports:
            self.client_close_attempted = True
            try:
                with self._track_client_close(for_exit=for_exit, skip_plain_ids=skip_plain_ids):
                    if effective_exit_args is None:
                        await self.client.aclose()
                    else:
                        await self.client.__aexit__(*effective_exit_args)
                self.client_closed = True
            except asyncio.CancelledError as exc:
                if effective_exit_args is None:
                    raise
                first_error = exc
            except Exception as exc:
                first_error = exc
        retry_exit_args = (
            effective_exit_args if effective_exit_args is not None else (self.exit_args or (None, None, None))
        )
        for use_exit, close in pending:
            try:
                if use_exit:
                    await close.__aexit__(*retry_exit_args)
                else:
                    await close.aclose()
            except asyncio.CancelledError as exc:
                if for_exit or self.from_exit:
                    self._sync_exit_completion()
                if self.completed:
                    self.exit_args = None
                if first_error is None or effective_exit_args is None or isinstance(first_error, Exception):
                    if first_error is not None and exc.__cause__ is None and first_error is not exc:
                        exc.__cause__ = first_error
                    raise
                raise first_error from exc
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if for_exit or self.from_exit:
            self._sync_exit_completion()
        if self.completed:
            self.exit_args = None
        if first_error is not None:
            raise first_error


def _warn_displaced_close_failure(close_err: Exception) -> None:
    try:
        warnings.warn(f"Failed to close displaced httpx client: {close_err}", ResourceWarning, stacklevel=3)
    except Warning:
        logger.warning("Failed to close displaced httpx client: %s", close_err)


def _encode_request(request_kwargs: dict[str, Any]) -> dict[str, Any]:
    if "json" not in request_kwargs:
        return request_kwargs
    kwargs = dict(request_kwargs)
    payload = kwargs.pop("json")
    if isinstance(payload, _DeferredJSONBody):
        payload = payload.resolve()
    kwargs["content"] = _encode_json(payload)
    headers = httpx2.Headers(kwargs.get("headers"))
    headers.setdefault("Content-Type", "application/json")
    kwargs["headers"] = headers
    return kwargs


async def _encode_request_async(request_kwargs: dict[str, Any]) -> dict[str, Any]:
    if "json" in request_kwargs and _is_large_json_payload(request_kwargs["json"]):
        return await asyncio.to_thread(_encode_request, request_kwargs)
    return _encode_request(request_kwargs)


_SSE_STREAM_PATHS = frozenset({"/api/v1/admin/audit/stream", "/api/v1/admin/records/stream"})


def _stream_timeout(timeout: httpx2.Timeout | None) -> httpx2.Timeout | None:
    if timeout is None:
        return None
    read = None if timeout.read is None else max(timeout.read, 90.0)
    return httpx2.Timeout(connect=timeout.connect, read=read, write=timeout.write, pool=timeout.pool)


def _long_poll_timeout(timeout: httpx2.Timeout | None, params: Any, client_params: Any = None) -> httpx2.Timeout | None:
    if timeout is None or timeout.read is None:
        return timeout
    wait_raw = None
    for mapping in (params, client_params):
        if mapping is None:
            continue
        if hasattr(mapping, "get"):
            val = mapping.get("wait")
            if val is not None:
                wait_raw = val
                break
    if wait_raw is None or isinstance(wait_raw, bool):
        return timeout
    try:
        wait_seconds = float(wait_raw)
    except (TypeError, ValueError, OverflowError):
        return timeout
    if not math.isfinite(wait_seconds) or wait_seconds <= 0:
        return timeout
    min_read = min(wait_seconds, 30.0) + 15.0
    if timeout.read >= min_read:
        return timeout
    return httpx2.Timeout(connect=timeout.connect, read=min_read, write=timeout.write, pool=timeout.pool)


@define
class Client:
    """A class for keeping track of data related to the API

    The following are accepted as keyword arguments and will be used to construct httpx Clients internally:

        ``base_url``: The base URL for the API, all requests are made to a relative path to this URL

        ``cookies``: A dictionary of cookies to be sent with every request

        ``headers``: A dictionary of headers to be sent with every request

        ``timeout``: Connect, read, write, and pool timeout settings (30 seconds each by default).
        Pass None to disable timeouts. An exceeded limit raises httpx2.TimeoutException.
        SSE and streamed calls raise the read timeout to at least 90 seconds, and long polls
        with ``wait`` raise it to at least min(wait, 30) + 15 seconds.

        ``verify_ssl``: Whether or not to verify the SSL certificate of the API server. This should be True in production,
        but can be set to False for testing purposes.

        ``follow_redirects``: Whether or not to follow redirects. Default value is False.

        ``httpx_args``: A dictionary of additional arguments to be passed to the ``httpx2.Client`` and ``httpx2.AsyncClient`` constructor.


    Attributes:
        max_response_bytes: Maximum accumulated decoded response bytes per SDK call, including redirects (64 MiB by default).
        raise_on_unexpected_status: Whether or not to raise an errors.UnexpectedStatus if the API returns a
            status code that was not documented in the source OpenAPI document. Can also be provided as a keyword
            argument to the constructor.
    """

    raise_on_unexpected_status: bool = field(default=False, kw_only=True)
    max_response_bytes: int = field(
        default=_DEFAULT_MAX_RESPONSE_BYTES, kw_only=True, validator=_validate_response_limit
    )
    _base_url: str = field(alias="base_url", repr=False)
    _cookies: dict[str, str] = field(factory=dict, kw_only=True, alias="cookies", repr=False, converter=dict)
    _headers: dict[str, str] = field(factory=dict, kw_only=True, alias="headers", repr=False, converter=dict)
    _timeout: httpx2.Timeout | None = field(factory=lambda: httpx2.Timeout(30.0), kw_only=True, alias="timeout")
    _verify_ssl: str | bool | ssl.SSLContext = field(default=True, kw_only=True, alias="verify_ssl")
    _follow_redirects: bool = field(default=False, kw_only=True, alias="follow_redirects")
    _httpx_args: dict[str, Any] = field(factory=dict, kw_only=True, alias="httpx_args", repr=False, converter=dict)
    _client: httpx2.Client | None = field(default=None, init=False)
    _async_client: httpx2.AsyncClient | None = field(default=None, init=False)
    _owns_client: bool = field(default=False, init=False, repr=False, eq=False)
    _owns_async_client: bool = field(default=False, init=False, repr=False, eq=False)
    _displaced_clients: dict[httpx2.Client, _ClientShutdown] = field(factory=dict, init=False, repr=False, eq=False)
    _displaced_async_clients: dict[httpx2.AsyncClient, _ClientShutdown] = field(
        factory=dict, init=False, repr=False, eq=False
    )
    _closing_clients: set[httpx2.Client] = field(factory=set, init=False, repr=False, eq=False)
    _closing_async_clients: set[httpx2.AsyncClient] = field(factory=set, init=False, repr=False, eq=False)
    _closing_sync_transports: dict[int, tuple[Any, int]] = field(factory=dict, init=False, repr=False, eq=False)
    _closing_async_transports: dict[int, tuple[Any, int]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_sync_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_sync_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_async_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_async_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _active_sync_requests: dict[httpx2.Client, set[object]] = field(factory=dict, init=False, repr=False, eq=False)
    _active_async_requests: dict[httpx2.AsyncClient, set[object]] = field(
        factory=dict, init=False, repr=False, eq=False
    )
    _has_manual_client: bool = field(default=False, init=False, repr=False)
    _manual_sync_client_closed: bool = field(default=False, init=False, repr=False, eq=False)
    _manual_async_client_closed: bool = field(default=False, init=False, repr=False, eq=False)
    _retired_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _retired_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _retired_transports_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _sync_client_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _async_client_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _context_client: httpx2.Client | None = field(default=None, init=False, repr=False, eq=False)
    _sync_context_entering: bool = field(default=False, init=False, repr=False, eq=False)
    _async_context_client: httpx2.AsyncClient | None = field(default=None, init=False, repr=False, eq=False)
    _async_context_entering: bool = field(default=False, init=False, repr=False, eq=False)

    def _request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        with self._stream_request(request_kwargs, stream_success=False) as response:
            return response

    @contextmanager
    def _stream_request(
        self, request_kwargs: dict[str, Any], *, stream_success: bool = True
    ) -> Generator[httpx2.Response, None, None]:
        budget = _ResponseBudget(self.max_response_bytes, stream_success=stream_success)
        request_token = object()
        while True:
            with self._sync_client_lock:
                client = self._client
                if client is not None:
                    if self._sync_context_entering:
                        _check_request_during_entry(client, self._context_client)
                    self._active_sync_requests.setdefault(client, set()).add(request_token)
                    break
            self.get_httpx_client()
        primary: BaseException | None = None
        try:
            kwargs = _encode_request(request_kwargs)
            if stream_success or kwargs.get("url") in _SSE_STREAM_PATHS:
                kwargs = {**kwargs, "timeout": _stream_timeout(client.timeout)}
            else:
                lp_timeout = _long_poll_timeout(client.timeout, kwargs.get("params"), getattr(client, "params", None))
                if lp_timeout is not client.timeout:
                    kwargs = {**kwargs, "timeout": lp_timeout}
            cm = client.stream(auth=_BudgetAuth(client.auth, budget), **kwargs)
            response = cm.__enter__()
            try:
                if stream_success and response.status_code == 200:
                    budget.streaming_final = True
                _limit_response(response)
                yield response
            except BaseException as body_exc:
                try:
                    cm.__exit__(type(body_exc), body_exc, body_exc.__traceback__)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        body_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if body_exc.__cause__ is None and close_err is not body_exc:
                        body_exc.__cause__ = close_err
                raise
            else:
                cm.__exit__(None, None, None)
        except BaseException as exc:
            primary = exc
            raise
        finally:
            budget.active = False
            to_close: list[httpx2.Client] = []
            client_transports = _underlying_transports(client)
            with self._sync_client_lock:
                tokens = self._active_sync_requests.get(client)
                if tokens is not None:
                    tokens.discard(request_token)
                    if not tokens:
                        del self._active_sync_requests[client]
                if not self._active_sync_requests.get(client):
                    if client in self._displaced_clients and client not in self._closing_clients:
                        self._closing_clients.add(client)
                        to_close.append(client)
                    for other in list(reversed(self._displaced_clients)):
                        if (
                            other is not client
                            and other not in self._closing_clients
                            and not self._active_sync_requests.get(other)
                            and any(
                                _transport_excluded(transport, client_transports)
                                for transport in _underlying_transports(other)
                            )
                        ):
                            self._closing_clients.add(other)
                            to_close.append(other)
            for index, displaced_client in enumerate(to_close):
                try:
                    self._close_displaced_client(displaced_client)
                except Exception as close_err:
                    if primary is None:
                        _warn_displaced_close_failure(close_err)
                    elif primary.__cause__ is None and close_err is not primary:
                        primary.__cause__ = close_err
                except BaseException:
                    with self._sync_client_lock:
                        self._closing_clients.difference_update(to_close[index + 1 :])
                    raise

    async def _async_request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        async with self._async_stream_request(request_kwargs, stream_success=False) as response:
            return response

    @asynccontextmanager
    async def _async_stream_request(
        self, request_kwargs: dict[str, Any], *, stream_success: bool = True
    ) -> AsyncGenerator[httpx2.Response, None]:
        budget = _ResponseBudget(self.max_response_bytes, stream_success=stream_success)
        request_token = object()
        while True:
            with self._async_client_lock:
                client = self._async_client
                if client is not None:
                    if self._async_context_entering:
                        _check_request_during_entry(client, self._async_context_client)
                    self._active_async_requests.setdefault(client, set()).add(request_token)
                    break
            self.get_async_httpx_client()
        primary: BaseException | None = None
        try:
            kwargs = await _encode_request_async(request_kwargs)
            if stream_success or kwargs.get("url") in _SSE_STREAM_PATHS:
                kwargs = {**kwargs, "timeout": _stream_timeout(client.timeout)}
            else:
                lp_timeout = _long_poll_timeout(client.timeout, kwargs.get("params"), getattr(client, "params", None))
                if lp_timeout is not client.timeout:
                    kwargs = {**kwargs, "timeout": lp_timeout}
            cm = client.stream(auth=_BudgetAuth(client.auth, budget), **kwargs)
            response = await cm.__aenter__()
            try:
                if stream_success and response.status_code == 200:
                    budget.streaming_final = True
                await _limit_async_response(response)
                yield response
            except BaseException as body_exc:
                try:
                    await cm.__aexit__(type(body_exc), body_exc, body_exc.__traceback__)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        body_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if body_exc.__cause__ is None and close_err is not body_exc:
                        body_exc.__cause__ = close_err
                raise
            else:
                await cm.__aexit__(None, None, None)
        except BaseException as exc:
            primary = exc
            raise
        finally:
            budget.active = False
            to_close: list[httpx2.AsyncClient] = []
            client_transports = _underlying_transports(client)
            with self._async_client_lock:
                tokens = self._active_async_requests.get(client)
                if tokens is not None:
                    tokens.discard(request_token)
                    if not tokens:
                        del self._active_async_requests[client]
                if not self._active_async_requests.get(client):
                    if client in self._displaced_async_clients and client not in self._closing_async_clients:
                        self._closing_async_clients.add(client)
                        to_close.append(client)
                    for other in list(reversed(self._displaced_async_clients)):
                        if (
                            other is not client
                            and other not in self._closing_async_clients
                            and not self._active_async_requests.get(other)
                            and any(
                                _transport_excluded(transport, client_transports)
                                for transport in _underlying_transports(other)
                            )
                        ):
                            self._closing_async_clients.add(other)
                            to_close.append(other)
            for index, displaced_client in enumerate(to_close):
                try:
                    await self._close_displaced_async_client(displaced_client)
                except Exception as close_err:
                    if primary is None:
                        _warn_displaced_close_failure(close_err)
                    elif primary.__cause__ is None and close_err is not primary:
                        primary.__cause__ = close_err
                except BaseException:
                    with self._async_client_lock:
                        self._closing_async_clients.difference_update(to_close[index + 1 :])
                    raise

    def _get_headers(self) -> dict[str, str]:
        headers = dict(self._headers)
        _validate_credential_headers(headers)
        return headers

    def _sdk_auth_header(self) -> str | None:
        return None

    def _remember_transport(
        self,
        weak_store: dict[int, ReferenceType[Any]],
        strong_store: dict[int, Any],
        transport: Any,
    ) -> None:
        lock = self._retired_transports_lock
        transport_id = id(transport)

        def discard(dead: ReferenceType[Any], transport_id: int = transport_id) -> None:
            # Finalizers can run on any thread, including while this lock is held.
            with lock:
                if weak_store.get(transport_id) is dead:
                    del weak_store[transport_id]

        with lock:
            try:
                weak_store[transport_id] = ref(transport, discard)
            except TypeError:
                strong_store[transport_id] = transport

    def _has_remembered_transport(
        self,
        weak_store: dict[int, ReferenceType[Any]],
        strong_store: dict[int, Any],
        transport: Any,
    ) -> bool:
        transport_id = id(transport)
        with self._retired_transports_lock:
            stored = weak_store.get(transport_id)
            if stored is not None and stored() is transport:
                return True
            return strong_store.get(transport_id) is transport

    def _retire_transports(self, client: httpx2.Client | httpx2.AsyncClient) -> None:
        # Read the transports installed on the failed client, since httpx_args may have changed.
        for wrapper in (client._transport, *client._mounts.values()):
            if wrapper is not None:
                self._remember_transport(self._retired_transports, self._retired_strong_transports, wrapper.transport)

    def _ensure_copyable(self) -> None:
        if self._has_manual_client:
            raise ValueError("Cannot copy a manually supplied HTTPX client; configure that client directly")

        if self._httpx_args.get("transport") is not None or self._httpx_args.get("mounts"):
            raise ValueError("Cannot copy a client configured with a live transport or mounts")

    def with_headers(self, headers: dict[str, str]) -> "Client":
        """Get a new client matching this one with additional headers"""
        self._ensure_copyable()
        incoming = {key.lower() for key in headers}
        merged = {key: value for key, value in self._headers.items() if key.lower() not in incoming}
        merged.update(headers)
        return evolve(self, headers=merged)

    def with_cookies(self, cookies: dict[str, str]) -> "Client":
        """Get a new client matching this one with additional cookies"""
        self._ensure_copyable()
        return evolve(self, cookies={**self._cookies, **cookies})

    def with_timeout(self, timeout: httpx2.Timeout) -> "Client":
        """Get a new client matching this one with a new timeout configuration"""
        self._ensure_copyable()
        return evolve(self, timeout=timeout)

    def _ensure_sync_transports_usable(self, transports: tuple[Any, ...]) -> None:
        if any(
            self._has_remembered_transport(self._retired_transports, self._retired_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot reuse a transport retired after failed context entry")
        if any(
            ((entry := self._closing_sync_transports.get(id(t))) is not None and entry[0] is t)
            or self._has_remembered_transport(self._closed_sync_transports, self._closed_sync_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot install a closed or closing httpx client")

    def set_httpx_client(self: _ClientT, client: httpx2.Client) -> _ClientT:
        """Manually set the underlying httpx2.Client

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._sync_client_lock:
            transports = _underlying_transports(client)
            if client in self._displaced_clients or client in self._closing_clients or client.is_closed:
                raise RuntimeError("Cannot install a closed or closing httpx client")
            self._ensure_sync_transports_usable(transports)
            _wrap_transports(client, _SyncTransport)
            displaced = None
            if client is not self._client:
                if self._owns_client and self._client is not self._context_client:
                    displaced = self._client
                self._owns_client = False
            self._client = client
            self._has_manual_client = True
            self._manual_sync_client_closed = False
            exclude = _underlying_transports(client)
            close = displaced is not None and self._schedule_displaced_sync_close(displaced, exclude=exclude)
        if close and displaced is not None:
            self._close_displaced_client(displaced)
        return self

    def _schedule_displaced_sync_close(
        self,
        client: httpx2.Client,
        *,
        exclude: tuple[Any, ...] = (),
        exit_args: tuple[Any, Any, Any] | None = None,
        entered_counts: dict[int, int] | None = None,
    ) -> bool:
        """Mark a displaced client under the sync lock and return whether to close it now."""
        if client not in self._displaced_clients:
            self._displaced_clients[client] = _ClientShutdown(
                client, exclude=exclude, exit_args=exit_args, entered_counts=entered_counts
            )
        if client in self._closing_clients or self._active_sync_requests.get(client):
            return False
        self._closing_clients.add(client)
        return True

    def _claim_sync_transport_close(
        self, closing_client: httpx2.Client, transport: Any, exit_args=None, slot=None
    ) -> Any:
        raw = transport.transport if isinstance(transport, _TransportGuard) else transport
        tid = id(raw)
        with self._sync_client_lock:
            active = self._client
            if (
                active is not None
                and active is not closing_client
                and not active.is_closed
                and _transport_excluded(raw, _underlying_transports(active))
            ):
                if exit_args is not None and _ClientShutdown._has_custom_exit(transport, asynchronous=False):
                    # Partial entry unwind has no slot yet. Its scheduled shutdown
                    # will transfer the exit once it has a retryable slot.
                    if slot is None or _transfer_exit(
                        active,
                        transport,
                        exit_args,
                        slot,
                        self._sync_client_lock,
                        self._displaced_clients,
                        self._closing_clients,
                        closing_client,
                    ):
                        return _DEFERRED_TRANSPORT_CLOSE
                elif exit_args is None or _handoff_inherited_exit(active, transport):
                    return None
            if any(
                other is not closing_client and tokens and _transport_excluded(raw, _underlying_transports(other))
                for other, tokens in self._active_sync_requests.copy().items()
            ):
                return _DEFERRED_TRANSPORT_CLOSE
            _, count = self._closing_sync_transports.get(tid, (raw, 0))
            self._closing_sync_transports[tid] = (raw, count + 1)

        def release(closed: bool = False) -> None:
            with self._sync_client_lock:
                if closed:
                    self._remember_transport(self._closed_sync_transports, self._closed_sync_strong_transports, raw)
                entry = self._closing_sync_transports.get(tid)
                if entry is not None and entry[0] is raw:
                    if entry[1] <= 1:
                        del self._closing_sync_transports[tid]
                    else:
                        self._closing_sync_transports[tid] = (raw, entry[1] - 1)

        return release

    def _close_displaced_client(self, client: httpx2.Client) -> None:
        with self._sync_client_lock:
            shutdown = self._displaced_clients[client]
        try:
            shutdown.close(claim_close=lambda t, args, slot: self._claim_sync_transport_close(client, t, args, slot))
        finally:
            with self._sync_client_lock:
                self._closing_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_clients[client]

    def close_displaced_clients(self) -> None:
        """Retry closing replaced SDK-owned clients outside a client context."""
        with self._sync_client_lock:
            displaced = list(reversed(self._displaced_clients))
        first_error: Exception | None = None
        for client in displaced:
            with self._sync_client_lock:
                if (
                    client not in self._displaced_clients
                    or client in self._closing_clients
                    or self._active_sync_requests.get(client)
                ):
                    continue
                self._closing_clients.add(client)
            try:
                self._close_displaced_client(client)
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if first_error is not None:
            raise first_error

    def get_httpx_client(self) -> httpx2.Client:
        """Get the underlying httpx2.Client, constructing it on first use."""
        with self._sync_client_lock:
            published = self._client
            if published is not None:
                return published
            if self._manual_sync_client_closed:
                raise RuntimeError("Manual httpx client was closed by context exit; call set_httpx_client()")
            args = dict(self._httpx_args)
            if args.get("mounts") is not None:
                args["mounts"] = dict(args["mounts"])
            transports = tuple(t for t in _configured_transports(args) if t is not None)
            self._ensure_sync_transports_usable(transports)
        candidate = httpx2.Client(
            base_url=self._base_url,
            cookies=self._cookies,
            headers=self._get_headers(),
            timeout=self._timeout,
            verify=self._verify_ssl,
            follow_redirects=self._follow_redirects,
            **args,
        )
        _wrap_transports(candidate, _SyncTransport, managed=True, header_name=self._sdk_auth_header())
        usable_error: RuntimeError | None = None
        with self._sync_client_lock:
            published = self._client
            if published is None:
                if self._manual_sync_client_closed:
                    usable_error = RuntimeError(
                        "Manual httpx client was closed by context exit; call set_httpx_client()"
                    )
                else:
                    try:
                        self._ensure_sync_transports_usable(transports)
                    except RuntimeError as exc:
                        usable_error = exc
                    else:
                        self._client = candidate
                        self._owns_client = True
                        return candidate
        _detach_shared_transports(candidate, args, httpx2.BaseTransport)
        candidate.close()
        if usable_error is not None:
            raise usable_error
        return published

    def __enter__(self: _ClientT) -> _ClientT:
        """Enter a context manager for self.client—you cannot enter twice (see httpx docs)"""
        while True:
            with self._sync_client_lock:
                if self._context_client is not None:
                    raise RuntimeError("Cannot enter the client context twice")
                client = self._client
                _check_context_entry(client, self._httpx_args, self._active_sync_requests)
                if client is not None:
                    self._context_client = client
                    owned = self._owns_client
                    self._sync_context_entering = True
                    break
            self.get_httpx_client()
        # HTTPX2 rejects an already opened caller context before entering
        # any transports. Only unwind a context this call actually started.
        unopened = getattr(getattr(client, "_state", None), "name", None) == "UNOPENED"
        try:
            with _reserve_mount_entries(client):
                client.__enter__()
        except BaseException as entry_exc:
            unwind = owned or (unopened and getattr(getattr(client, "_state", None), "name", None) == "OPENED")
            exited: list[Any] = []
            failed_counts: dict[int, int] = {}
            interrupted = False
            try:
                with self._sync_client_lock:
                    # Unpublish before unwinding any partially entered transports.
                    if unwind:
                        self._retire_transports(client)
                        if client is self._client:
                            self._client = None
                            self._owns_client = False
                            self._manual_sync_client_closed = not owned
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _SyncTransport):
                            all_ok = True
                            had_entries = wrapper._entry_count > 0
                            while wrapper._entry_count > 0:
                                release = self._claim_sync_transport_close(
                                    client, wrapper, (type(entry_exc), entry_exc, entry_exc.__traceback__)
                                )
                                if release is None:
                                    continue
                                if release is _DEFERRED_TRANSPORT_CLOSE:
                                    all_ok = False
                                    break
                                closed = False
                                slot = _TransportClose(wrapper)
                                try:
                                    wrapper._exit((type(entry_exc), entry_exc, entry_exc.__traceback__), slot)
                                    closed = True
                                except BaseException as exit_err:
                                    # An older deferred exit can raise after this slot succeeded.
                                    closed = slot.completed
                                    if not closed:
                                        wrapper._leave_entry()
                                        all_ok = False
                                        failed_counts[id(wrapper)] = failed_counts.get(id(wrapper), 0) + 1
                                    if not isinstance(exit_err, (Exception, GeneratorExit)) and isinstance(
                                        entry_exc, (Exception, GeneratorExit)
                                    ):
                                        # The older exit may interrupt after our last slot completed.
                                        if all_ok and not wrapper._entry_count:
                                            exited.append(wrapper.transport)
                                        interrupted = True
                                        raise
                                    if entry_exc.__cause__ is None and exit_err is not entry_exc:
                                        entry_exc.__cause__ = exit_err
                                finally:
                                    release(closed)
                            if had_entries and all_ok:
                                exited.append(wrapper.transport)
            finally:
                entered_counts: dict[int, int] = {}
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _SyncTransport):
                            rem = failed_counts.get(id(wrapper), 0) + wrapper._entry_count
                            if rem > 0:
                                entered_counts[id(wrapper)] = rem
                entry_exit_args = (type(entry_exc), entry_exc, entry_exc.__traceback__) if entered_counts else None
                with self._sync_client_lock:
                    self._context_client = None
                    self._sync_context_entering = False
                    if unwind and interrupted:
                        if client not in self._displaced_clients:
                            self._displaced_clients[client] = _ClientShutdown(
                                client,
                                exclude=tuple(exited),
                                exit_args=entry_exit_args,
                                entered_counts=entered_counts or None,
                            )
                        close = False
                    else:
                        close = unwind and self._schedule_displaced_sync_close(
                            client,
                            exclude=tuple(exited),
                            exit_args=entry_exit_args,
                            entered_counts=entered_counts or None,
                        )
            if close:
                try:
                    self._close_displaced_client(client)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        entry_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if entry_exc.__cause__ is None and close_err is not entry_exc:
                        entry_exc.__cause__ = close_err
            raise
        with self._sync_client_lock:
            self._sync_context_entering = False
        return self

    def __exit__(self, exc_type: Any, exc_val: BaseException | None, exc_tb: Any) -> None:
        """Exit a context manager for internal httpx2.Client (see httpx docs)"""
        with self._sync_client_lock:
            client = self._context_client
            if client is None:
                raise RuntimeError("Cannot exit a client context that has not been entered")
            if self._sync_context_entering:
                raise RuntimeError("Cannot exit a client context while it is entering")
            deferred = False
            if self._client is client:
                self._manual_sync_client_closed = not self._owns_client
                self._client = None
                self._owns_client = False
            if self._active_sync_requests.get(client):
                deferred = True
                self._schedule_displaced_sync_close(
                    client,
                    exit_args=(exc_type, exc_val, exc_tb),
                )
                self._context_client = None
            else:
                self._closing_clients.add(client)
        if deferred:
            primary = exc_val
            try:
                self.close_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            return
        shutdown = _ClientShutdown(client)
        primary = exc_val
        try:
            shutdown.close(
                exit_args=(exc_type, exc_val, exc_tb),
                claim_close=lambda t, args, slot: self._claim_sync_transport_close(client, t, args, slot),
            )
        except BaseException as client_exc:
            if primary is None or (
                not isinstance(client_exc, (Exception, GeneratorExit))
                and isinstance(primary, (Exception, GeneratorExit))
            ):
                primary = client_exc
                raise
            if primary.__cause__ is None and client_exc is not primary:
                primary.__cause__ = client_exc
        finally:
            try:
                self.close_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            finally:
                with self._sync_client_lock:
                    self._closing_clients.discard(client)
                    if shutdown.from_exit:
                        shutdown._sync_exit_completion()
                    if not shutdown.completed:
                        self._displaced_clients[client] = shutdown
                    self._context_client = None

    def _ensure_async_transports_usable(self, transports: tuple[Any, ...]) -> None:
        if any(
            self._has_remembered_transport(self._retired_transports, self._retired_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot reuse a transport retired after failed context entry")
        if any(
            ((entry := self._closing_async_transports.get(id(t))) is not None and entry[0] is t)
            or self._has_remembered_transport(self._closed_async_transports, self._closed_async_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot install a closed or closing httpx client")

    def set_async_httpx_client(self: _ClientT, async_client: httpx2.AsyncClient) -> _ClientT:
        """Manually set the underlying httpx2.AsyncClient

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        Displaced SDK clients are closed on async context exit, by awaiting aclose_displaced_clients(),
        or when their last in-flight SDK request finishes.
        """
        with self._async_client_lock:
            transports = _underlying_transports(async_client)
            if (
                async_client in self._displaced_async_clients
                or async_client in self._closing_async_clients
                or async_client.is_closed
            ):
                raise RuntimeError("Cannot install a closed or closing httpx client")
            self._ensure_async_transports_usable(transports)
            _wrap_transports(async_client, _AsyncTransport)
            previous = self._async_client
            if async_client is not previous:
                if (
                    self._owns_async_client
                    and previous is not None
                    and previous is not self._async_context_client
                    and previous not in self._displaced_async_clients
                ):
                    self._displaced_async_clients[previous] = _ClientShutdown(
                        previous, exclude=_underlying_transports(async_client)
                    )
                self._async_client = async_client
                self._owns_async_client = False
            self._has_manual_client = True
            self._manual_async_client_closed = False
        return self

    async def aclose_displaced_clients(self) -> None:
        """Close replaced SDK-owned async clients outside a client context."""
        with self._async_client_lock:
            displaced = list(reversed(self._displaced_async_clients))
        first_error: Exception | None = None
        for client in displaced:
            with self._async_client_lock:
                if (
                    client not in self._displaced_async_clients
                    or client in self._closing_async_clients
                    or self._active_async_requests.get(client)
                ):
                    continue
                self._closing_async_clients.add(client)
            try:
                await self._close_displaced_async_client(client)
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if first_error is not None:
            raise first_error

    def _claim_async_transport_close(
        self, closing_client: httpx2.AsyncClient, transport: Any, exit_args=None, slot=None
    ) -> Any:
        raw = transport.transport if isinstance(transport, _TransportGuard) else transport
        tid = id(raw)
        with self._async_client_lock:
            active = self._async_client
            if (
                active is not None
                and active is not closing_client
                and not active.is_closed
                and _transport_excluded(raw, _underlying_transports(active))
            ):
                if exit_args is not None and _ClientShutdown._has_custom_exit(transport, asynchronous=True):
                    # Partial entry unwind has no slot yet. Its scheduled shutdown
                    # will transfer the exit once it has a retryable slot.
                    if slot is None or _transfer_exit(
                        active,
                        transport,
                        exit_args,
                        slot,
                        self._async_client_lock,
                        self._displaced_async_clients,
                        self._closing_async_clients,
                        closing_client,
                    ):
                        return _DEFERRED_TRANSPORT_CLOSE
                elif exit_args is None or _handoff_inherited_exit(active, transport):
                    return None
            if any(
                other is not closing_client and tokens and _transport_excluded(raw, _underlying_transports(other))
                for other, tokens in self._active_async_requests.copy().items()
            ):
                return _DEFERRED_TRANSPORT_CLOSE
            _, count = self._closing_async_transports.get(tid, (raw, 0))
            self._closing_async_transports[tid] = (raw, count + 1)

        def release(closed: bool = False) -> None:
            with self._async_client_lock:
                if closed:
                    self._remember_transport(self._closed_async_transports, self._closed_async_strong_transports, raw)
                entry = self._closing_async_transports.get(tid)
                if entry is not None and entry[0] is raw:
                    if entry[1] <= 1:
                        del self._closing_async_transports[tid]
                    else:
                        self._closing_async_transports[tid] = (raw, entry[1] - 1)

        return release

    async def _close_displaced_async_client(self, client: httpx2.AsyncClient) -> None:
        with self._async_client_lock:
            shutdown = self._displaced_async_clients[client]
        try:
            await shutdown.aclose(
                claim_close=lambda t, args, slot: self._claim_async_transport_close(client, t, args, slot)
            )
        finally:
            with self._async_client_lock:
                self._closing_async_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_async_clients[client]

    def get_async_httpx_client(self) -> httpx2.AsyncClient:
        """Get the underlying httpx2.AsyncClient, constructing it on first use."""
        with self._async_client_lock:
            published = self._async_client
            if published is not None:
                return published
            if self._manual_async_client_closed:
                raise RuntimeError("Manual httpx client was closed by context exit; call set_async_httpx_client()")
            args = dict(self._httpx_args)
            if args.get("mounts") is not None:
                args["mounts"] = dict(args["mounts"])
            transports = tuple(t for t in _configured_transports(args) if t is not None)
            self._ensure_async_transports_usable(transports)
        candidate = httpx2.AsyncClient(
            base_url=self._base_url,
            cookies=self._cookies,
            headers=self._get_headers(),
            timeout=self._timeout,
            verify=self._verify_ssl,
            follow_redirects=self._follow_redirects,
            **args,
        )
        _wrap_transports(candidate, _AsyncTransport, managed=True, header_name=self._sdk_auth_header())
        usable_error: RuntimeError | None = None
        with self._async_client_lock:
            published = self._async_client
            if published is None:
                if self._manual_async_client_closed:
                    usable_error = RuntimeError(
                        "Manual httpx client was closed by context exit; call set_async_httpx_client()"
                    )
                else:
                    try:
                        self._ensure_async_transports_usable(transports)
                    except RuntimeError as exc:
                        usable_error = exc
                    else:
                        self._async_client = candidate
                        self._owns_async_client = True
                        return candidate
        _detach_shared_transports(candidate, args, httpx2.AsyncBaseTransport)
        self._close_async_duplicate(candidate)
        if usable_error is not None:
            raise usable_error
        return published

    def _close_async_duplicate(self, client: httpx2.AsyncClient) -> None:
        shutdown = _ClientShutdown(client)
        with self._async_client_lock:
            self._displaced_async_clients[client] = shutdown
            self._closing_async_clients.add(client)

        def release() -> None:
            with self._async_client_lock:
                self._closing_async_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_async_clients[client]

        def done(task: asyncio.Task[None]) -> None:
            _PENDING_CLOSES.discard(task)
            release()
            if not task.cancelled() and (error := task.exception()) is not None:
                _warn_displaced_close_failure(error)

        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            try:
                asyncio.run(shutdown.aclose())
            except Exception as exc:
                _warn_displaced_close_failure(exc)
            finally:
                release()
        else:
            task = loop.create_task(shutdown.aclose())
            _PENDING_CLOSES.add(task)
            task.add_done_callback(done)

    async def __aenter__(self: _ClientT) -> _ClientT:
        """Enter a context manager for underlying httpx2.AsyncClient—you cannot enter twice (see httpx docs)"""
        while True:
            with self._async_client_lock:
                if self._async_context_client is not None:
                    raise RuntimeError("Cannot enter the async client context twice")
                client = self._async_client
                _check_context_entry(client, self._httpx_args, self._active_async_requests)
                if client is not None:
                    self._async_context_client = client
                    owned = self._owns_async_client
                    self._async_context_entering = True
                    break
            self.get_async_httpx_client()
        # HTTPX2 rejects an already opened caller context before entering
        # any transports. Only unwind a context this call actually started.
        unopened = getattr(getattr(client, "_state", None), "name", None) == "UNOPENED"
        try:
            with _reserve_mount_entries(client):
                await client.__aenter__()
        except BaseException as entry_exc:
            unwind = owned or (unopened and getattr(getattr(client, "_state", None), "name", None) == "OPENED")
            exited: list[Any] = []
            failed_counts: dict[int, int] = {}
            interrupted = False
            try:
                with self._async_client_lock:
                    # Unpublish before unwinding any partially entered transports.
                    if unwind:
                        self._retire_transports(client)
                        if client is self._async_client:
                            self._async_client = None
                            self._owns_async_client = False
                            self._manual_async_client_closed = not owned
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _AsyncTransport):
                            all_ok = True
                            had_entries = wrapper._entry_count > 0
                            while wrapper._entry_count > 0:
                                release = self._claim_async_transport_close(
                                    client, wrapper, (type(entry_exc), entry_exc, entry_exc.__traceback__)
                                )
                                if release is None:
                                    continue
                                if release is _DEFERRED_TRANSPORT_CLOSE:
                                    all_ok = False
                                    break
                                closed = False
                                slot = _TransportClose(wrapper)
                                try:
                                    await wrapper._exit((type(entry_exc), entry_exc, entry_exc.__traceback__), slot)
                                    closed = True
                                except BaseException as exit_err:
                                    # An older deferred exit can raise after this slot succeeded.
                                    closed = slot.completed
                                    if not closed:
                                        wrapper._leave_entry()
                                        all_ok = False
                                        failed_counts[id(wrapper)] = failed_counts.get(id(wrapper), 0) + 1
                                    if not isinstance(exit_err, (Exception, GeneratorExit)) and isinstance(
                                        entry_exc, (Exception, GeneratorExit)
                                    ):
                                        # The older exit may interrupt after our last slot completed.
                                        if all_ok and not wrapper._entry_count:
                                            exited.append(wrapper.transport)
                                        interrupted = True
                                        raise
                                    if entry_exc.__cause__ is None and exit_err is not entry_exc:
                                        entry_exc.__cause__ = exit_err
                                finally:
                                    release(closed)
                            if had_entries and all_ok:
                                exited.append(wrapper.transport)
            finally:
                entered_counts: dict[int, int] = {}
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _AsyncTransport):
                            rem = failed_counts.get(id(wrapper), 0) + wrapper._entry_count
                            if rem > 0:
                                entered_counts[id(wrapper)] = rem
                entry_exit_args = (type(entry_exc), entry_exc, entry_exc.__traceback__) if entered_counts else None
                with self._async_client_lock:
                    self._async_context_client = None
                    self._async_context_entering = False
                    if unwind:
                        self._displaced_async_clients[client] = _ClientShutdown(
                            client,
                            exclude=tuple(exited),
                            exit_args=entry_exit_args,
                            entered_counts=entered_counts or None,
                        )
                    close = unwind and not interrupted and not self._active_async_requests.get(client)
                    if close:
                        self._closing_async_clients.add(client)
            if close:
                try:
                    await self._close_displaced_async_client(client)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        entry_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if entry_exc.__cause__ is None and close_err is not entry_exc:
                        entry_exc.__cause__ = close_err
            raise
        with self._async_client_lock:
            self._async_context_entering = False
        return self

    async def __aexit__(self, exc_type: Any, exc_val: BaseException | None, exc_tb: Any) -> None:
        """Exit a context manager for underlying httpx2.AsyncClient (see httpx docs)"""
        with self._async_client_lock:
            client = self._async_context_client
            if client is None:
                raise RuntimeError("Cannot exit an async client context that has not been entered")
            if self._async_context_entering:
                raise RuntimeError("Cannot exit a client context while it is entering")
            deferred = False
            if self._async_client is client:
                self._manual_async_client_closed = not self._owns_async_client
                self._async_client = None
                self._owns_async_client = False
            if self._active_async_requests.get(client):
                deferred = True
                if client not in self._displaced_async_clients:
                    self._displaced_async_clients[client] = _ClientShutdown(
                        client,
                        exit_args=(exc_type, exc_val, exc_tb),
                    )
                self._async_context_client = None
            else:
                self._closing_async_clients.add(client)
        if deferred:
            primary = exc_val
            try:
                await self.aclose_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            return
        shutdown = _ClientShutdown(client)
        primary = exc_val
        try:
            await shutdown.aclose(
                exit_args=(exc_type, exc_val, exc_tb),
                claim_close=lambda t, args, slot: self._claim_async_transport_close(client, t, args, slot),
            )
        except BaseException as client_exc:
            if primary is None or (
                not isinstance(client_exc, (Exception, GeneratorExit))
                and isinstance(primary, (Exception, GeneratorExit))
            ):
                primary = client_exc
                raise
            if primary.__cause__ is None and client_exc is not primary:
                primary.__cause__ = client_exc
        finally:
            try:
                await self.aclose_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            finally:
                with self._async_client_lock:
                    self._closing_async_clients.discard(client)
                    if shutdown.from_exit:
                        shutdown._sync_exit_completion()
                    if not shutdown.completed:
                        self._displaced_async_clients[client] = shutdown
                    self._async_context_client = None


@define
class AuthenticatedClient:
    """A Client which has been authenticated for use on secured endpoints

    The following are accepted as keyword arguments and will be used to construct httpx Clients internally:

        ``base_url``: The base URL for the API, all requests are made to a relative path to this URL

        ``cookies``: A dictionary of cookies to be sent with every request

        ``headers``: A dictionary of headers to be sent with every request

        ``timeout``: Connect, read, write, and pool timeout settings (30 seconds each by default).
        Pass None to disable timeouts. An exceeded limit raises httpx2.TimeoutException.
        SSE and streamed calls raise the read timeout to at least 90 seconds, and long polls
        with ``wait`` raise it to at least min(wait, 30) + 15 seconds.

        ``verify_ssl``: Whether or not to verify the SSL certificate of the API server. This should be True in production,
        but can be set to False for testing purposes.

        ``follow_redirects``: Whether or not to follow redirects. Default value is False.

        ``httpx_args``: A dictionary of additional arguments to be passed to the ``httpx2.Client`` and ``httpx2.AsyncClient`` constructor.


    Attributes:
        max_response_bytes: Maximum accumulated decoded response bytes per SDK call, including redirects (64 MiB by default).
        raise_on_unexpected_status: Whether or not to raise an errors.UnexpectedStatus if the API returns a
            status code that was not documented in the source OpenAPI document. Can also be provided as a keyword
            argument to the constructor.
        token: The token to use for authentication
        prefix: The prefix to use for the Authorization header
        auth_header_name: The name of the Authorization header
    """

    raise_on_unexpected_status: bool = field(default=False, kw_only=True)
    max_response_bytes: int = field(
        default=_DEFAULT_MAX_RESPONSE_BYTES, kw_only=True, validator=_validate_response_limit
    )
    _base_url: str = field(alias="base_url", repr=False)
    _cookies: dict[str, str] = field(factory=dict, kw_only=True, alias="cookies", repr=False, converter=dict)
    _headers: dict[str, str] = field(factory=dict, kw_only=True, alias="headers", repr=False, converter=dict)
    _timeout: httpx2.Timeout | None = field(factory=lambda: httpx2.Timeout(30.0), kw_only=True, alias="timeout")
    _verify_ssl: str | bool | ssl.SSLContext = field(default=True, kw_only=True, alias="verify_ssl")
    _follow_redirects: bool = field(default=False, kw_only=True, alias="follow_redirects")
    _httpx_args: dict[str, Any] = field(factory=dict, kw_only=True, alias="httpx_args", repr=False, converter=dict)
    _client: httpx2.Client | None = field(default=None, init=False)
    _async_client: httpx2.AsyncClient | None = field(default=None, init=False)
    _owns_client: bool = field(default=False, init=False, repr=False, eq=False)
    _owns_async_client: bool = field(default=False, init=False, repr=False, eq=False)
    _displaced_clients: dict[httpx2.Client, _ClientShutdown] = field(factory=dict, init=False, repr=False, eq=False)
    _displaced_async_clients: dict[httpx2.AsyncClient, _ClientShutdown] = field(
        factory=dict, init=False, repr=False, eq=False
    )
    _closing_clients: set[httpx2.Client] = field(factory=set, init=False, repr=False, eq=False)
    _closing_async_clients: set[httpx2.AsyncClient] = field(factory=set, init=False, repr=False, eq=False)
    _closing_sync_transports: dict[int, tuple[Any, int]] = field(factory=dict, init=False, repr=False, eq=False)
    _closing_async_transports: dict[int, tuple[Any, int]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_sync_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_sync_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_async_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _closed_async_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _active_sync_requests: dict[httpx2.Client, set[object]] = field(factory=dict, init=False, repr=False, eq=False)
    _active_async_requests: dict[httpx2.AsyncClient, set[object]] = field(
        factory=dict, init=False, repr=False, eq=False
    )
    _has_manual_client: bool = field(default=False, init=False, repr=False)
    _manual_sync_client_closed: bool = field(default=False, init=False, repr=False, eq=False)
    _manual_async_client_closed: bool = field(default=False, init=False, repr=False, eq=False)
    _retired_transports: dict[int, ReferenceType[Any]] = field(factory=dict, init=False, repr=False, eq=False)
    _retired_strong_transports: dict[int, Any] = field(factory=dict, init=False, repr=False, eq=False)
    _retired_transports_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _sync_client_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _async_client_lock: RLock = field(factory=RLock, init=False, repr=False, eq=False)
    _context_client: httpx2.Client | None = field(default=None, init=False, repr=False, eq=False)
    _sync_context_entering: bool = field(default=False, init=False, repr=False, eq=False)
    _async_context_client: httpx2.AsyncClient | None = field(default=None, init=False, repr=False, eq=False)
    _async_context_entering: bool = field(default=False, init=False, repr=False, eq=False)

    token: str = field(repr=False)
    prefix: str = "Bearer"
    auth_header_name: str = "Authorization"

    def _request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        with self._stream_request(request_kwargs, stream_success=False) as response:
            return response

    @contextmanager
    def _stream_request(
        self, request_kwargs: dict[str, Any], *, stream_success: bool = True
    ) -> Generator[httpx2.Response, None, None]:
        budget = _ResponseBudget(self.max_response_bytes, stream_success=stream_success)
        request_token = object()
        while True:
            with self._sync_client_lock:
                client = self._client
                if client is not None:
                    if self._sync_context_entering:
                        _check_request_during_entry(client, self._context_client)
                    self._active_sync_requests.setdefault(client, set()).add(request_token)
                    break
            self.get_httpx_client()
        primary: BaseException | None = None
        try:
            kwargs = _encode_request(request_kwargs)
            if stream_success or kwargs.get("url") in _SSE_STREAM_PATHS:
                kwargs = {**kwargs, "timeout": _stream_timeout(client.timeout)}
            else:
                lp_timeout = _long_poll_timeout(client.timeout, kwargs.get("params"), getattr(client, "params", None))
                if lp_timeout is not client.timeout:
                    kwargs = {**kwargs, "timeout": lp_timeout}
            cm = client.stream(auth=_BudgetAuth(client.auth, budget), **kwargs)
            response = cm.__enter__()
            try:
                if stream_success and response.status_code == 200:
                    budget.streaming_final = True
                _limit_response(response)
                yield response
            except BaseException as body_exc:
                try:
                    cm.__exit__(type(body_exc), body_exc, body_exc.__traceback__)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        body_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if body_exc.__cause__ is None and close_err is not body_exc:
                        body_exc.__cause__ = close_err
                raise
            else:
                cm.__exit__(None, None, None)
        except BaseException as exc:
            primary = exc
            raise
        finally:
            budget.active = False
            to_close: list[httpx2.Client] = []
            client_transports = _underlying_transports(client)
            with self._sync_client_lock:
                tokens = self._active_sync_requests.get(client)
                if tokens is not None:
                    tokens.discard(request_token)
                    if not tokens:
                        del self._active_sync_requests[client]
                if not self._active_sync_requests.get(client):
                    if client in self._displaced_clients and client not in self._closing_clients:
                        self._closing_clients.add(client)
                        to_close.append(client)
                    for other in list(reversed(self._displaced_clients)):
                        if (
                            other is not client
                            and other not in self._closing_clients
                            and not self._active_sync_requests.get(other)
                            and any(
                                _transport_excluded(transport, client_transports)
                                for transport in _underlying_transports(other)
                            )
                        ):
                            self._closing_clients.add(other)
                            to_close.append(other)
            for index, displaced_client in enumerate(to_close):
                try:
                    self._close_displaced_client(displaced_client)
                except Exception as close_err:
                    if primary is None:
                        _warn_displaced_close_failure(close_err)
                    elif primary.__cause__ is None and close_err is not primary:
                        primary.__cause__ = close_err
                except BaseException:
                    with self._sync_client_lock:
                        self._closing_clients.difference_update(to_close[index + 1 :])
                    raise

    async def _async_request(self, request_kwargs: dict[str, Any]) -> httpx2.Response:
        async with self._async_stream_request(request_kwargs, stream_success=False) as response:
            return response

    @asynccontextmanager
    async def _async_stream_request(
        self, request_kwargs: dict[str, Any], *, stream_success: bool = True
    ) -> AsyncGenerator[httpx2.Response, None]:
        budget = _ResponseBudget(self.max_response_bytes, stream_success=stream_success)
        request_token = object()
        while True:
            with self._async_client_lock:
                client = self._async_client
                if client is not None:
                    if self._async_context_entering:
                        _check_request_during_entry(client, self._async_context_client)
                    self._active_async_requests.setdefault(client, set()).add(request_token)
                    break
            self.get_async_httpx_client()
        primary: BaseException | None = None
        try:
            kwargs = await _encode_request_async(request_kwargs)
            if stream_success or kwargs.get("url") in _SSE_STREAM_PATHS:
                kwargs = {**kwargs, "timeout": _stream_timeout(client.timeout)}
            else:
                lp_timeout = _long_poll_timeout(client.timeout, kwargs.get("params"), getattr(client, "params", None))
                if lp_timeout is not client.timeout:
                    kwargs = {**kwargs, "timeout": lp_timeout}
            cm = client.stream(auth=_BudgetAuth(client.auth, budget), **kwargs)
            response = await cm.__aenter__()
            try:
                if stream_success and response.status_code == 200:
                    budget.streaming_final = True
                await _limit_async_response(response)
                yield response
            except BaseException as body_exc:
                try:
                    await cm.__aexit__(type(body_exc), body_exc, body_exc.__traceback__)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        body_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if body_exc.__cause__ is None and close_err is not body_exc:
                        body_exc.__cause__ = close_err
                raise
            else:
                await cm.__aexit__(None, None, None)
        except BaseException as exc:
            primary = exc
            raise
        finally:
            budget.active = False
            to_close: list[httpx2.AsyncClient] = []
            client_transports = _underlying_transports(client)
            with self._async_client_lock:
                tokens = self._active_async_requests.get(client)
                if tokens is not None:
                    tokens.discard(request_token)
                    if not tokens:
                        del self._active_async_requests[client]
                if not self._active_async_requests.get(client):
                    if client in self._displaced_async_clients and client not in self._closing_async_clients:
                        self._closing_async_clients.add(client)
                        to_close.append(client)
                    for other in list(reversed(self._displaced_async_clients)):
                        if (
                            other is not client
                            and other not in self._closing_async_clients
                            and not self._active_async_requests.get(other)
                            and any(
                                _transport_excluded(transport, client_transports)
                                for transport in _underlying_transports(other)
                            )
                        ):
                            self._closing_async_clients.add(other)
                            to_close.append(other)
            for index, displaced_client in enumerate(to_close):
                try:
                    await self._close_displaced_async_client(displaced_client)
                except Exception as close_err:
                    if primary is None:
                        _warn_displaced_close_failure(close_err)
                    elif primary.__cause__ is None and close_err is not primary:
                        primary.__cause__ = close_err
                except BaseException:
                    with self._async_client_lock:
                        self._closing_async_clients.difference_update(to_close[index + 1 :])
                    raise

    def _get_headers(self) -> dict[str, str]:
        for value in (self.token, self.prefix, self.auth_header_name):
            if not isinstance(value, str) or any(not 0x20 <= ord(char) <= 0x7E for char in value):
                raise ValueError("Authentication fields must contain printable ASCII characters")
        header_name = self.auth_header_name.lower()
        if not header_name or any(not (c.isalnum() or c in "!#$%&'*+-.^_`|~") for c in header_name):
            raise ValueError("Authentication header name must be a valid HTTP token")
        if not self.token or " " in self.token or " " in self.prefix:
            raise ValueError("Authentication token and prefix must not be empty or contain whitespace")
        headers = {key: value for key, value in self._headers.items() if key.lower() != header_name}
        _validate_credential_headers(headers)
        value = f"{self.prefix} {self.token}" if self.prefix else self.token
        if value != value.strip(" "):
            raise ValueError("Authentication header must not have surrounding whitespace")
        headers[self.auth_header_name] = value
        return headers

    def _sdk_auth_header(self) -> str | None:
        return self.auth_header_name

    def _remember_transport(
        self,
        weak_store: dict[int, ReferenceType[Any]],
        strong_store: dict[int, Any],
        transport: Any,
    ) -> None:
        lock = self._retired_transports_lock
        transport_id = id(transport)

        def discard(dead: ReferenceType[Any], transport_id: int = transport_id) -> None:
            # Finalizers can run on any thread, including while this lock is held.
            with lock:
                if weak_store.get(transport_id) is dead:
                    del weak_store[transport_id]

        with lock:
            try:
                weak_store[transport_id] = ref(transport, discard)
            except TypeError:
                strong_store[transport_id] = transport

    def _has_remembered_transport(
        self,
        weak_store: dict[int, ReferenceType[Any]],
        strong_store: dict[int, Any],
        transport: Any,
    ) -> bool:
        transport_id = id(transport)
        with self._retired_transports_lock:
            stored = weak_store.get(transport_id)
            if stored is not None and stored() is transport:
                return True
            return strong_store.get(transport_id) is transport

    def _retire_transports(self, client: httpx2.Client | httpx2.AsyncClient) -> None:
        # Read the transports installed on the failed client, since httpx_args may have changed.
        for wrapper in (client._transport, *client._mounts.values()):
            if wrapper is not None:
                self._remember_transport(self._retired_transports, self._retired_strong_transports, wrapper.transport)

    def _ensure_copyable(self) -> None:
        if self._has_manual_client:
            raise ValueError("Cannot copy a manually supplied HTTPX client; configure that client directly")

        if self._httpx_args.get("transport") is not None or self._httpx_args.get("mounts"):
            raise ValueError("Cannot copy a client configured with a live transport or mounts")

    def with_headers(self, headers: dict[str, str]) -> "AuthenticatedClient":
        """Get a new client matching this one with additional headers"""
        self._ensure_copyable()
        incoming = {key.lower() for key in headers}
        merged = {key: value for key, value in self._headers.items() if key.lower() not in incoming}
        merged.update(headers)
        return evolve(self, headers=merged)

    def with_cookies(self, cookies: dict[str, str]) -> "AuthenticatedClient":
        """Get a new client matching this one with additional cookies"""
        self._ensure_copyable()
        return evolve(self, cookies={**self._cookies, **cookies})

    def with_timeout(self, timeout: httpx2.Timeout) -> "AuthenticatedClient":
        """Get a new client matching this one with a new timeout configuration"""
        self._ensure_copyable()
        return evolve(self, timeout=timeout)

    def _ensure_sync_transports_usable(self, transports: tuple[Any, ...]) -> None:
        if any(
            self._has_remembered_transport(self._retired_transports, self._retired_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot reuse a transport retired after failed context entry")
        if any(
            ((entry := self._closing_sync_transports.get(id(t))) is not None and entry[0] is t)
            or self._has_remembered_transport(self._closed_sync_transports, self._closed_sync_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot install a closed or closing httpx client")

    def set_httpx_client(self: _ClientT, client: httpx2.Client) -> _ClientT:
        """Manually set the underlying httpx2.Client

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        """
        with self._sync_client_lock:
            transports = _underlying_transports(client)
            if client in self._displaced_clients or client in self._closing_clients or client.is_closed:
                raise RuntimeError("Cannot install a closed or closing httpx client")
            self._ensure_sync_transports_usable(transports)
            _wrap_transports(client, _SyncTransport)
            displaced = None
            if client is not self._client:
                if self._owns_client and self._client is not self._context_client:
                    displaced = self._client
                self._owns_client = False
            self._client = client
            self._has_manual_client = True
            self._manual_sync_client_closed = False
            exclude = _underlying_transports(client)
            close = displaced is not None and self._schedule_displaced_sync_close(displaced, exclude=exclude)
        if close and displaced is not None:
            self._close_displaced_client(displaced)
        return self

    def _schedule_displaced_sync_close(
        self,
        client: httpx2.Client,
        *,
        exclude: tuple[Any, ...] = (),
        exit_args: tuple[Any, Any, Any] | None = None,
        entered_counts: dict[int, int] | None = None,
    ) -> bool:
        """Mark a displaced client under the sync lock and return whether to close it now."""
        if client not in self._displaced_clients:
            self._displaced_clients[client] = _ClientShutdown(
                client, exclude=exclude, exit_args=exit_args, entered_counts=entered_counts
            )
        if client in self._closing_clients or self._active_sync_requests.get(client):
            return False
        self._closing_clients.add(client)
        return True

    def _claim_sync_transport_close(
        self, closing_client: httpx2.Client, transport: Any, exit_args=None, slot=None
    ) -> Any:
        raw = transport.transport if isinstance(transport, _TransportGuard) else transport
        tid = id(raw)
        with self._sync_client_lock:
            active = self._client
            if (
                active is not None
                and active is not closing_client
                and not active.is_closed
                and _transport_excluded(raw, _underlying_transports(active))
            ):
                if exit_args is not None and _ClientShutdown._has_custom_exit(transport, asynchronous=False):
                    # Partial entry unwind has no slot yet. Its scheduled shutdown
                    # will transfer the exit once it has a retryable slot.
                    if slot is None or _transfer_exit(
                        active,
                        transport,
                        exit_args,
                        slot,
                        self._sync_client_lock,
                        self._displaced_clients,
                        self._closing_clients,
                        closing_client,
                    ):
                        return _DEFERRED_TRANSPORT_CLOSE
                elif exit_args is None or _handoff_inherited_exit(active, transport):
                    return None
            if any(
                other is not closing_client and tokens and _transport_excluded(raw, _underlying_transports(other))
                for other, tokens in self._active_sync_requests.copy().items()
            ):
                return _DEFERRED_TRANSPORT_CLOSE
            _, count = self._closing_sync_transports.get(tid, (raw, 0))
            self._closing_sync_transports[tid] = (raw, count + 1)

        def release(closed: bool = False) -> None:
            with self._sync_client_lock:
                if closed:
                    self._remember_transport(self._closed_sync_transports, self._closed_sync_strong_transports, raw)
                entry = self._closing_sync_transports.get(tid)
                if entry is not None and entry[0] is raw:
                    if entry[1] <= 1:
                        del self._closing_sync_transports[tid]
                    else:
                        self._closing_sync_transports[tid] = (raw, entry[1] - 1)

        return release

    def _close_displaced_client(self, client: httpx2.Client) -> None:
        with self._sync_client_lock:
            shutdown = self._displaced_clients[client]
        try:
            shutdown.close(claim_close=lambda t, args, slot: self._claim_sync_transport_close(client, t, args, slot))
        finally:
            with self._sync_client_lock:
                self._closing_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_clients[client]

    def close_displaced_clients(self) -> None:
        """Retry closing replaced SDK-owned clients outside a client context."""
        with self._sync_client_lock:
            displaced = list(reversed(self._displaced_clients))
        first_error: Exception | None = None
        for client in displaced:
            with self._sync_client_lock:
                if (
                    client not in self._displaced_clients
                    or client in self._closing_clients
                    or self._active_sync_requests.get(client)
                ):
                    continue
                self._closing_clients.add(client)
            try:
                self._close_displaced_client(client)
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if first_error is not None:
            raise first_error

    def get_httpx_client(self) -> httpx2.Client:
        """Get the underlying httpx2.Client, constructing it on first use."""
        with self._sync_client_lock:
            published = self._client
            if published is not None:
                return published
            if self._manual_sync_client_closed:
                raise RuntimeError("Manual httpx client was closed by context exit; call set_httpx_client()")
            args = dict(self._httpx_args)
            if args.get("mounts") is not None:
                args["mounts"] = dict(args["mounts"])
            transports = tuple(t for t in _configured_transports(args) if t is not None)
            self._ensure_sync_transports_usable(transports)
        candidate = httpx2.Client(
            base_url=self._base_url,
            cookies=self._cookies,
            headers=self._get_headers(),
            timeout=self._timeout,
            verify=self._verify_ssl,
            follow_redirects=self._follow_redirects,
            **args,
        )
        _wrap_transports(candidate, _SyncTransport, managed=True, header_name=self._sdk_auth_header())
        usable_error: RuntimeError | None = None
        with self._sync_client_lock:
            published = self._client
            if published is None:
                if self._manual_sync_client_closed:
                    usable_error = RuntimeError(
                        "Manual httpx client was closed by context exit; call set_httpx_client()"
                    )
                else:
                    try:
                        self._ensure_sync_transports_usable(transports)
                    except RuntimeError as exc:
                        usable_error = exc
                    else:
                        self._client = candidate
                        self._owns_client = True
                        return candidate
        _detach_shared_transports(candidate, args, httpx2.BaseTransport)
        candidate.close()
        if usable_error is not None:
            raise usable_error
        return published

    def __enter__(self: _ClientT) -> _ClientT:
        """Enter a context manager for self.client—you cannot enter twice (see httpx docs)"""
        while True:
            with self._sync_client_lock:
                if self._context_client is not None:
                    raise RuntimeError("Cannot enter the client context twice")
                client = self._client
                _check_context_entry(client, self._httpx_args, self._active_sync_requests)
                if client is not None:
                    self._context_client = client
                    owned = self._owns_client
                    self._sync_context_entering = True
                    break
            self.get_httpx_client()
        # HTTPX2 rejects an already opened caller context before entering
        # any transports. Only unwind a context this call actually started.
        unopened = getattr(getattr(client, "_state", None), "name", None) == "UNOPENED"
        try:
            with _reserve_mount_entries(client):
                client.__enter__()
        except BaseException as entry_exc:
            unwind = owned or (unopened and getattr(getattr(client, "_state", None), "name", None) == "OPENED")
            exited: list[Any] = []
            failed_counts: dict[int, int] = {}
            interrupted = False
            try:
                with self._sync_client_lock:
                    # Unpublish before unwinding any partially entered transports.
                    if unwind:
                        self._retire_transports(client)
                        if client is self._client:
                            self._client = None
                            self._owns_client = False
                            self._manual_sync_client_closed = not owned
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _SyncTransport):
                            all_ok = True
                            had_entries = wrapper._entry_count > 0
                            while wrapper._entry_count > 0:
                                release = self._claim_sync_transport_close(
                                    client, wrapper, (type(entry_exc), entry_exc, entry_exc.__traceback__)
                                )
                                if release is None:
                                    continue
                                if release is _DEFERRED_TRANSPORT_CLOSE:
                                    all_ok = False
                                    break
                                closed = False
                                slot = _TransportClose(wrapper)
                                try:
                                    wrapper._exit((type(entry_exc), entry_exc, entry_exc.__traceback__), slot)
                                    closed = True
                                except BaseException as exit_err:
                                    # An older deferred exit can raise after this slot succeeded.
                                    closed = slot.completed
                                    if not closed:
                                        wrapper._leave_entry()
                                        all_ok = False
                                        failed_counts[id(wrapper)] = failed_counts.get(id(wrapper), 0) + 1
                                    if not isinstance(exit_err, (Exception, GeneratorExit)) and isinstance(
                                        entry_exc, (Exception, GeneratorExit)
                                    ):
                                        # The older exit may interrupt after our last slot completed.
                                        if all_ok and not wrapper._entry_count:
                                            exited.append(wrapper.transport)
                                        interrupted = True
                                        raise
                                    if entry_exc.__cause__ is None and exit_err is not entry_exc:
                                        entry_exc.__cause__ = exit_err
                                finally:
                                    release(closed)
                            if had_entries and all_ok:
                                exited.append(wrapper.transport)
            finally:
                entered_counts: dict[int, int] = {}
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _SyncTransport):
                            rem = failed_counts.get(id(wrapper), 0) + wrapper._entry_count
                            if rem > 0:
                                entered_counts[id(wrapper)] = rem
                entry_exit_args = (type(entry_exc), entry_exc, entry_exc.__traceback__) if entered_counts else None
                with self._sync_client_lock:
                    self._context_client = None
                    self._sync_context_entering = False
                    if unwind and interrupted:
                        if client not in self._displaced_clients:
                            self._displaced_clients[client] = _ClientShutdown(
                                client,
                                exclude=tuple(exited),
                                exit_args=entry_exit_args,
                                entered_counts=entered_counts or None,
                            )
                        close = False
                    else:
                        close = unwind and self._schedule_displaced_sync_close(
                            client,
                            exclude=tuple(exited),
                            exit_args=entry_exit_args,
                            entered_counts=entered_counts or None,
                        )
            if close:
                try:
                    self._close_displaced_client(client)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        entry_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if entry_exc.__cause__ is None and close_err is not entry_exc:
                        entry_exc.__cause__ = close_err
            raise
        with self._sync_client_lock:
            self._sync_context_entering = False
        return self

    def __exit__(self, exc_type: Any, exc_val: BaseException | None, exc_tb: Any) -> None:
        """Exit a context manager for internal httpx2.Client (see httpx docs)"""
        with self._sync_client_lock:
            client = self._context_client
            if client is None:
                raise RuntimeError("Cannot exit a client context that has not been entered")
            if self._sync_context_entering:
                raise RuntimeError("Cannot exit a client context while it is entering")
            deferred = False
            if self._client is client:
                self._manual_sync_client_closed = not self._owns_client
                self._client = None
                self._owns_client = False
            if self._active_sync_requests.get(client):
                deferred = True
                self._schedule_displaced_sync_close(
                    client,
                    exit_args=(exc_type, exc_val, exc_tb),
                )
                self._context_client = None
            else:
                self._closing_clients.add(client)
        if deferred:
            primary = exc_val
            try:
                self.close_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            return
        shutdown = _ClientShutdown(client)
        primary = exc_val
        try:
            shutdown.close(
                exit_args=(exc_type, exc_val, exc_tb),
                claim_close=lambda t, args, slot: self._claim_sync_transport_close(client, t, args, slot),
            )
        except BaseException as client_exc:
            if primary is None or (
                not isinstance(client_exc, (Exception, GeneratorExit))
                and isinstance(primary, (Exception, GeneratorExit))
            ):
                primary = client_exc
                raise
            if primary.__cause__ is None and client_exc is not primary:
                primary.__cause__ = client_exc
        finally:
            try:
                self.close_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            finally:
                with self._sync_client_lock:
                    self._closing_clients.discard(client)
                    if shutdown.from_exit:
                        shutdown._sync_exit_completion()
                    if not shutdown.completed:
                        self._displaced_clients[client] = shutdown
                    self._context_client = None

    def _ensure_async_transports_usable(self, transports: tuple[Any, ...]) -> None:
        if any(
            self._has_remembered_transport(self._retired_transports, self._retired_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot reuse a transport retired after failed context entry")
        if any(
            ((entry := self._closing_async_transports.get(id(t))) is not None and entry[0] is t)
            or self._has_remembered_transport(self._closed_async_transports, self._closed_async_strong_transports, t)
            for t in transports
        ):
            raise RuntimeError("Cannot install a closed or closing httpx client")

    def set_async_httpx_client(self: _ClientT, async_client: httpx2.AsyncClient) -> _ClientT:
        """Manually set the underlying httpx2.AsyncClient

        **NOTE**: This will override any other settings on the client, including cookies, headers, and timeout.
        Displaced SDK clients are closed on async context exit, by awaiting aclose_displaced_clients(),
        or when their last in-flight SDK request finishes.
        """
        with self._async_client_lock:
            transports = _underlying_transports(async_client)
            if (
                async_client in self._displaced_async_clients
                or async_client in self._closing_async_clients
                or async_client.is_closed
            ):
                raise RuntimeError("Cannot install a closed or closing httpx client")
            self._ensure_async_transports_usable(transports)
            _wrap_transports(async_client, _AsyncTransport)
            previous = self._async_client
            if async_client is not previous:
                if (
                    self._owns_async_client
                    and previous is not None
                    and previous is not self._async_context_client
                    and previous not in self._displaced_async_clients
                ):
                    self._displaced_async_clients[previous] = _ClientShutdown(
                        previous, exclude=_underlying_transports(async_client)
                    )
                self._async_client = async_client
                self._owns_async_client = False
            self._has_manual_client = True
            self._manual_async_client_closed = False
        return self

    async def aclose_displaced_clients(self) -> None:
        """Close replaced SDK-owned async clients outside a client context."""
        with self._async_client_lock:
            displaced = list(reversed(self._displaced_async_clients))
        first_error: Exception | None = None
        for client in displaced:
            with self._async_client_lock:
                if (
                    client not in self._displaced_async_clients
                    or client in self._closing_async_clients
                    or self._active_async_requests.get(client)
                ):
                    continue
                self._closing_async_clients.add(client)
            try:
                await self._close_displaced_async_client(client)
            except Exception as exc:
                if first_error is None:
                    first_error = exc
        if first_error is not None:
            raise first_error

    def _claim_async_transport_close(
        self, closing_client: httpx2.AsyncClient, transport: Any, exit_args=None, slot=None
    ) -> Any:
        raw = transport.transport if isinstance(transport, _TransportGuard) else transport
        tid = id(raw)
        with self._async_client_lock:
            active = self._async_client
            if (
                active is not None
                and active is not closing_client
                and not active.is_closed
                and _transport_excluded(raw, _underlying_transports(active))
            ):
                if exit_args is not None and _ClientShutdown._has_custom_exit(transport, asynchronous=True):
                    # Partial entry unwind has no slot yet. Its scheduled shutdown
                    # will transfer the exit once it has a retryable slot.
                    if slot is None or _transfer_exit(
                        active,
                        transport,
                        exit_args,
                        slot,
                        self._async_client_lock,
                        self._displaced_async_clients,
                        self._closing_async_clients,
                        closing_client,
                    ):
                        return _DEFERRED_TRANSPORT_CLOSE
                elif exit_args is None or _handoff_inherited_exit(active, transport):
                    return None
            if any(
                other is not closing_client and tokens and _transport_excluded(raw, _underlying_transports(other))
                for other, tokens in self._active_async_requests.copy().items()
            ):
                return _DEFERRED_TRANSPORT_CLOSE
            _, count = self._closing_async_transports.get(tid, (raw, 0))
            self._closing_async_transports[tid] = (raw, count + 1)

        def release(closed: bool = False) -> None:
            with self._async_client_lock:
                if closed:
                    self._remember_transport(self._closed_async_transports, self._closed_async_strong_transports, raw)
                entry = self._closing_async_transports.get(tid)
                if entry is not None and entry[0] is raw:
                    if entry[1] <= 1:
                        del self._closing_async_transports[tid]
                    else:
                        self._closing_async_transports[tid] = (raw, entry[1] - 1)

        return release

    async def _close_displaced_async_client(self, client: httpx2.AsyncClient) -> None:
        with self._async_client_lock:
            shutdown = self._displaced_async_clients[client]
        try:
            await shutdown.aclose(
                claim_close=lambda t, args, slot: self._claim_async_transport_close(client, t, args, slot)
            )
        finally:
            with self._async_client_lock:
                self._closing_async_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_async_clients[client]

    def get_async_httpx_client(self) -> httpx2.AsyncClient:
        """Get the underlying httpx2.AsyncClient, constructing it on first use."""
        with self._async_client_lock:
            published = self._async_client
            if published is not None:
                return published
            if self._manual_async_client_closed:
                raise RuntimeError("Manual httpx client was closed by context exit; call set_async_httpx_client()")
            args = dict(self._httpx_args)
            if args.get("mounts") is not None:
                args["mounts"] = dict(args["mounts"])
            transports = tuple(t for t in _configured_transports(args) if t is not None)
            self._ensure_async_transports_usable(transports)
        candidate = httpx2.AsyncClient(
            base_url=self._base_url,
            cookies=self._cookies,
            headers=self._get_headers(),
            timeout=self._timeout,
            verify=self._verify_ssl,
            follow_redirects=self._follow_redirects,
            **args,
        )
        _wrap_transports(candidate, _AsyncTransport, managed=True, header_name=self._sdk_auth_header())
        usable_error: RuntimeError | None = None
        with self._async_client_lock:
            published = self._async_client
            if published is None:
                if self._manual_async_client_closed:
                    usable_error = RuntimeError(
                        "Manual httpx client was closed by context exit; call set_async_httpx_client()"
                    )
                else:
                    try:
                        self._ensure_async_transports_usable(transports)
                    except RuntimeError as exc:
                        usable_error = exc
                    else:
                        self._async_client = candidate
                        self._owns_async_client = True
                        return candidate
        _detach_shared_transports(candidate, args, httpx2.AsyncBaseTransport)
        self._close_async_duplicate(candidate)
        if usable_error is not None:
            raise usable_error
        return published

    def _close_async_duplicate(self, client: httpx2.AsyncClient) -> None:
        shutdown = _ClientShutdown(client)
        with self._async_client_lock:
            self._displaced_async_clients[client] = shutdown
            self._closing_async_clients.add(client)

        def release() -> None:
            with self._async_client_lock:
                self._closing_async_clients.remove(client)
                if shutdown.from_exit:
                    shutdown._sync_exit_completion()
                if shutdown.completed:
                    del self._displaced_async_clients[client]

        def done(task: asyncio.Task[None]) -> None:
            _PENDING_CLOSES.discard(task)
            release()
            if not task.cancelled() and (error := task.exception()) is not None:
                _warn_displaced_close_failure(error)

        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            try:
                asyncio.run(shutdown.aclose())
            except Exception as exc:
                _warn_displaced_close_failure(exc)
            finally:
                release()
        else:
            task = loop.create_task(shutdown.aclose())
            _PENDING_CLOSES.add(task)
            task.add_done_callback(done)

    async def __aenter__(self: _ClientT) -> _ClientT:
        """Enter a context manager for underlying httpx2.AsyncClient—you cannot enter twice (see httpx docs)"""
        while True:
            with self._async_client_lock:
                if self._async_context_client is not None:
                    raise RuntimeError("Cannot enter the async client context twice")
                client = self._async_client
                _check_context_entry(client, self._httpx_args, self._active_async_requests)
                if client is not None:
                    self._async_context_client = client
                    owned = self._owns_async_client
                    self._async_context_entering = True
                    break
            self.get_async_httpx_client()
        # HTTPX2 rejects an already opened caller context before entering
        # any transports. Only unwind a context this call actually started.
        unopened = getattr(getattr(client, "_state", None), "name", None) == "UNOPENED"
        try:
            with _reserve_mount_entries(client):
                await client.__aenter__()
        except BaseException as entry_exc:
            unwind = owned or (unopened and getattr(getattr(client, "_state", None), "name", None) == "OPENED")
            exited: list[Any] = []
            failed_counts: dict[int, int] = {}
            interrupted = False
            try:
                with self._async_client_lock:
                    # Unpublish before unwinding any partially entered transports.
                    if unwind:
                        self._retire_transports(client)
                        if client is self._async_client:
                            self._async_client = None
                            self._owns_async_client = False
                            self._manual_async_client_closed = not owned
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _AsyncTransport):
                            all_ok = True
                            had_entries = wrapper._entry_count > 0
                            while wrapper._entry_count > 0:
                                release = self._claim_async_transport_close(
                                    client, wrapper, (type(entry_exc), entry_exc, entry_exc.__traceback__)
                                )
                                if release is None:
                                    continue
                                if release is _DEFERRED_TRANSPORT_CLOSE:
                                    all_ok = False
                                    break
                                closed = False
                                slot = _TransportClose(wrapper)
                                try:
                                    await wrapper._exit((type(entry_exc), entry_exc, entry_exc.__traceback__), slot)
                                    closed = True
                                except BaseException as exit_err:
                                    # An older deferred exit can raise after this slot succeeded.
                                    closed = slot.completed
                                    if not closed:
                                        wrapper._leave_entry()
                                        all_ok = False
                                        failed_counts[id(wrapper)] = failed_counts.get(id(wrapper), 0) + 1
                                    if not isinstance(exit_err, (Exception, GeneratorExit)) and isinstance(
                                        entry_exc, (Exception, GeneratorExit)
                                    ):
                                        # The older exit may interrupt after our last slot completed.
                                        if all_ok and not wrapper._entry_count:
                                            exited.append(wrapper.transport)
                                        interrupted = True
                                        raise
                                    if entry_exc.__cause__ is None and exit_err is not entry_exc:
                                        entry_exc.__cause__ = exit_err
                                finally:
                                    release(closed)
                            if had_entries and all_ok:
                                exited.append(wrapper.transport)
            finally:
                entered_counts: dict[int, int] = {}
                if unwind:
                    for wrapper in (
                        getattr(client, "_transport", None),
                        *(getattr(client, "_mounts", None) or {}).values(),
                    ):
                        if isinstance(wrapper, _AsyncTransport):
                            rem = failed_counts.get(id(wrapper), 0) + wrapper._entry_count
                            if rem > 0:
                                entered_counts[id(wrapper)] = rem
                entry_exit_args = (type(entry_exc), entry_exc, entry_exc.__traceback__) if entered_counts else None
                with self._async_client_lock:
                    self._async_context_client = None
                    self._async_context_entering = False
                    if unwind:
                        self._displaced_async_clients[client] = _ClientShutdown(
                            client,
                            exclude=tuple(exited),
                            exit_args=entry_exit_args,
                            entered_counts=entered_counts or None,
                        )
                    close = unwind and not interrupted and not self._active_async_requests.get(client)
                    if close:
                        self._closing_async_clients.add(client)
            if close:
                try:
                    await self._close_displaced_async_client(client)
                except BaseException as close_err:
                    if not isinstance(close_err, (Exception, GeneratorExit)) and isinstance(
                        entry_exc, (Exception, GeneratorExit)
                    ):
                        raise
                    if entry_exc.__cause__ is None and close_err is not entry_exc:
                        entry_exc.__cause__ = close_err
            raise
        with self._async_client_lock:
            self._async_context_entering = False
        return self

    async def __aexit__(self, exc_type: Any, exc_val: BaseException | None, exc_tb: Any) -> None:
        """Exit a context manager for underlying httpx2.AsyncClient (see httpx docs)"""
        with self._async_client_lock:
            client = self._async_context_client
            if client is None:
                raise RuntimeError("Cannot exit an async client context that has not been entered")
            if self._async_context_entering:
                raise RuntimeError("Cannot exit a client context while it is entering")
            deferred = False
            if self._async_client is client:
                self._manual_async_client_closed = not self._owns_async_client
                self._async_client = None
                self._owns_async_client = False
            if self._active_async_requests.get(client):
                deferred = True
                if client not in self._displaced_async_clients:
                    self._displaced_async_clients[client] = _ClientShutdown(
                        client,
                        exit_args=(exc_type, exc_val, exc_tb),
                    )
                self._async_context_client = None
            else:
                self._closing_async_clients.add(client)
        if deferred:
            primary = exc_val
            try:
                await self.aclose_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            return
        shutdown = _ClientShutdown(client)
        primary = exc_val
        try:
            await shutdown.aclose(
                exit_args=(exc_type, exc_val, exc_tb),
                claim_close=lambda t, args, slot: self._claim_async_transport_close(client, t, args, slot),
            )
        except BaseException as client_exc:
            if primary is None or (
                not isinstance(client_exc, (Exception, GeneratorExit))
                and isinstance(primary, (Exception, GeneratorExit))
            ):
                primary = client_exc
                raise
            if primary.__cause__ is None and client_exc is not primary:
                primary.__cause__ = client_exc
        finally:
            try:
                await self.aclose_displaced_clients()
            except BaseException as close_err:
                if primary is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(primary, (Exception, GeneratorExit))
                ):
                    raise
                if primary.__cause__ is None and close_err is not primary:
                    primary.__cause__ = close_err
            finally:
                with self._async_client_lock:
                    self._closing_async_clients.discard(client)
                    if shutdown.from_exit:
                        shutdown._sync_exit_completion()
                    if not shutdown.completed:
                        self._displaced_async_clients[client] = shutdown
                    self._async_context_client = None
