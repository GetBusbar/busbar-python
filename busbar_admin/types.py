"""Contains some shared types for properties"""

import asyncio
import json
import math
import re
from collections.abc import AsyncIterator, Callable, Iterator, Mapping, MutableMapping, Sequence
from decimal import Decimal, InvalidOperation
from http import HTTPStatus
from typing import IO, Any, BinaryIO, Generic, Literal, TypeVar

from attrs import define, field

_JSON_NUMBER_TYPES = (Decimal, float, int)


def _unique_item_key(value: Any) -> Any:
    if isinstance(value, Mapping):
        return ("map", tuple(sorted((k, _unique_item_key(v)) for k, v in value.items())))
    if isinstance(value, list):
        return ("list", tuple(_unique_item_key(item) for item in value))
    if isinstance(value, tuple):
        return ("tuple", tuple(_unique_item_key(item) for item in value))
    if not isinstance(value, type) and callable(getattr(value, "to_dict", None)):
        return _unique_item_key(value.to_dict())
    if isinstance(value, bool):
        return ("bool", value)
    if isinstance(value, _JSON_NUMBER_TYPES):
        # Compare the decimal spelling emitted for floats, preserving exact integers and Decimals.
        return ("number", Decimal(str(value)) if isinstance(value, float) else value)
    return (type(value), value)


def _has_unique_items(items: Sequence[Any]) -> bool:
    seen: set[Any] = set()
    for item in items:
        key = _unique_item_key(item)
        if key in seen:
            return False
        seen.add(key)
    return True


def _check_set_remove_overlap(set_value: Any, remove_value: Any, *, json_pointers: bool = False) -> None:
    if isinstance(set_value, Unset) or isinstance(remove_value, Unset) or set_value is None or remove_value is None:
        return
    if not isinstance(set_value, Mapping) and callable(getattr(set_value, "to_dict", None)):
        set_map = set_value.to_dict()
    elif isinstance(set_value, Mapping):
        set_map = set_value
    else:
        return
    if not isinstance(remove_value, Sequence) or isinstance(remove_value, (str, bytes, bytearray)):
        return
    set_keys = {k for k in set_map if isinstance(k, str)}
    remove_keys = {k for k in remove_value if isinstance(k, str)}
    overlap = set_keys & remove_keys
    if overlap:
        first = sorted(overlap)[0]
        raise ValueError(f"Overlapping key {first!r} cannot appear in both 'set' and 'remove'")
    if not json_pointers:
        return
    # RFC 6901 pointer paths (starting with '/') also overlap when one is an ancestor of another.
    pointer_sets = [k for k in set_keys if k.startswith("/")]
    pointer_removes = [k for k in remove_keys if k.startswith("/")]
    for s_path in pointer_sets:
        for r_path in pointer_removes:
            if s_path.startswith(r_path + "/") or r_path.startswith(s_path + "/"):
                raise ValueError(f"Overlapping paths {s_path!r} and {r_path!r} in 'set' and 'remove'")


class _DeferredJSONBody:
    __slots__ = ("body",)

    def __init__(self, body: Any) -> None:
        self.body = body

    def resolve(self) -> Any:
        body = self.body
        if isinstance(body, (list, tuple)):
            return [
                item.to_dict() if not isinstance(item, type) and callable(getattr(item, "to_dict", None)) else item
                for item in body
            ]
        if not isinstance(body, type) and callable(getattr(body, "to_dict", None)):
            return body.to_dict()
        return body


def _parse_decimal(token: str) -> Decimal:
    try:
        return Decimal(token)
    except InvalidOperation as exc:
        raise ValueError("JSON number is out of range for Decimal") from exc


def _reject_nonfinite_json_constant(token: str) -> None:
    raise ValueError(f"Invalid JSON number: {token}")


def _decode_json(content: bytes) -> Any:
    try:
        return json.loads(content, parse_float=_parse_decimal, parse_constant=_reject_nonfinite_json_constant)
    except RecursionError as exc:
        raise ValueError("JSON document is nested too deeply") from exc
    except UnicodeDecodeError:
        raise ValueError("JSON document is not valid UTF-8") from None


_IDEMPOTENCY_KEY_PATTERN = re.compile(r"[A-Za-z0-9._:-]{1,128}")


def _idempotency_key(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("Idempotency-Key must be a string")
    if _IDEMPOTENCY_KEY_PATTERN.fullmatch(value) is None:
        raise ValueError(f"Idempotency-Key must match {_IDEMPOTENCY_KEY_PATTERN.pattern}")
    return value


_AMOUNT_PATTERN = re.compile(r"-?[0-9]+")


def _validate_amount(value: Any, name: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"Expected a string for {name}")
    if _AMOUNT_PATTERN.fullmatch(value) is None:
        raise ValueError(f"Invalid amount for {name}: expected decimal integer string")
    return value


def _validate_nonnegative_number(value: Any, name: str) -> Decimal | float | int:
    if not isinstance(value, _JSON_NUMBER_TYPES) or isinstance(value, bool):
        raise TypeError(f"Expected a number for {name}")
    # Check finiteness first: NaN Decimals cannot be ordered. Integers are always finite,
    # and math.isfinite overflows on large ones.
    if (isinstance(value, Decimal) and not value.is_finite()) or (
        isinstance(value, float) and not math.isfinite(value)
    ):
        raise ValueError(f"{name} must be finite")
    if value < 0:
        raise ValueError(f"{name} must be >= 0")
    return value


_HTTP_TOKEN = r"[!#$%&'*+.^_`~|0-9A-Za-z-]+"
_SSE_PARAMETER = re.compile(
    rf';[ \t]*(?:({_HTTP_TOKEN})[ \t]*=[ \t]*({_HTTP_TOKEN}|"(?:[^"\\\r\n]|\\[^\r\n])*")[ \t]*)?(?=;|$)'
)


def _validate_sse_content_type(response: Any) -> None:
    content_type = response.headers.get("content-type")
    if not isinstance(content_type, str) or not content_type.strip():
        raise ValueError("Expected text/event-stream Content-Type header on SSE 200 response")
    media_type = content_type.partition(";")[0].strip().lower()
    if media_type != "text/event-stream":
        raise ValueError(f"Expected text/event-stream Content-Type, got {media_type!r}")
    # Consume complete quoted strings, including escaped quotes and embedded semicolons.
    pos = content_type.find(";")
    while 0 <= pos < len(content_type):
        match = _SSE_PARAMETER.match(content_type, pos)
        if match is None:
            raise ValueError("Malformed Content-Type parameter for text/event-stream")
        pos = match.end()
        name, value = match.groups()
        if name and name.lower() == "charset":
            if value.startswith('"'):
                value = re.sub(r"\\(.)", r"\1", value[1:-1])
            if value.lower() not in ("utf-8", "utf8"):
                raise ValueError(f"Unsupported SSE charset: {value!r}")


def to_standard_json(value: Any) -> Any:
    """Convert exact Decimal JSON trees into standard Python JSON types (float)."""
    if isinstance(value, Decimal):
        if not value.is_finite():
            raise ValueError("JSON numbers must be finite")
        converted = float(value)
        if not math.isfinite(converted):
            raise ValueError("JSON number is out of range for float")
        return converted
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("JSON numbers must be finite")
        return value
    if isinstance(value, Mapping):
        return {key: to_standard_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_standard_json(item) for item in value]
    if not isinstance(value, type) and callable(getattr(value, "to_dict", None)):
        return to_standard_json(value.to_dict())
    return value


_ASYNC_PARSE_OFFLOAD_BYTES = 32 * 1024


async def _build_response_async(builder: Callable[..., "Response[T]"], *, client: Any, response: Any) -> "Response[T]":
    if len(response.content) >= _ASYNC_PARSE_OFFLOAD_BYTES:
        return await asyncio.to_thread(builder, client=client, response=response)
    return builder(client=client, response=response)


def _is_large_json_payload(value: Any, threshold: int = _ASYNC_PARSE_OFFLOAD_BYTES) -> bool:
    total = 0
    stack = [value.body if isinstance(value, _DeferredJSONBody) else value]
    while stack:
        item = stack.pop()
        if isinstance(item, _DeferredJSONBody):
            stack.append(item.body)
        elif not isinstance(item, type) and callable(getattr(item, "to_dict", None)):
            attrs_attrs = getattr(type(item), "__attrs_attrs__", None)
            if attrs_attrs is not None:
                for attr in attrs_attrs:
                    stack.append(getattr(item, attr.name))
            elif hasattr(item, "__dict__"):
                stack.extend(item.__dict__.values())
            else:
                total += threshold
        elif isinstance(item, str):
            total += len(item) + 2
        elif isinstance(item, bytes):
            total += len(item)
        elif isinstance(item, Mapping):
            total += 2 + 4 * len(item)
            if total >= threshold:
                return True
            for key, nested in item.items():
                total += len(key) + 2 if isinstance(key, str) else 8
                stack.append(nested)
        elif isinstance(item, (list, tuple)):
            total += 2 + len(item)
            if total >= threshold:
                return True
            stack.extend(item)
        else:
            total += 8
        if total >= threshold:
            return True
    return False


_UTF8_BOM = b"\xef\xbb\xbf"
_SSE_NEWLINE = re.compile(rb"[\r\n]")


class _SSEFrames:
    """Split decoded response bytes on SSE line endings, with a budget per frame."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.frame = bytearray()
        self.line_start = 0
        self.after_cr = False
        self.has_field = False
        self.discarding_comment = False
        self.bom_prefix: bytes | None = b""

    def _append(self, chunk: bytes, start: int, end: int) -> None:
        if len(self.frame) + end - start > self.limit:
            raise ValueError("Admin SSE frame exceeds configured size limit")
        self.frame.extend(memoryview(chunk)[start:end])

    def _is_leading_comment(self, chunk: bytes, start: int, end: int) -> bool:
        return self.discarding_comment or (
            start < end and not self.has_field and not self.frame and chunk[start] == ord(":")
        )

    def feed(self, chunk: bytes) -> Iterator[str]:
        start = 0
        if self.bom_prefix is not None:
            prefix = self.bom_prefix
            needed = len(_UTF8_BOM) - len(prefix)
            candidate = prefix + chunk[:needed]
            if _UTF8_BOM.startswith(candidate):
                if len(candidate) < len(_UTF8_BOM):
                    self.bom_prefix = candidate
                    return
                start = needed
            else:
                self._append(prefix, 0, len(prefix))
            self.bom_prefix = None
        for match in _SSE_NEWLINE.finditer(chunk, start):
            end = match.start()
            newline = chunk[end]
            if self.after_cr and start == end and newline == 10:
                self.after_cr = False
                start = end + 1
                continue
            self.after_cr = newline == 13
            if self._is_leading_comment(chunk, start, end):
                self.discarding_comment = False
                start = end + 1
                continue
            self._append(chunk, start, end)
            start = end + 1
            line_end = len(self.frame)
            line_start = self.line_start
            self._append(b"\n", 0, 1)
            if line_start == line_end:
                frame = self.frame.decode("utf-8", errors="replace") if self.has_field else None
                self.frame.clear()
                self.line_start = 0
                self.has_field = False
                if frame is not None:
                    yield frame
            else:
                self.has_field = True
                self.line_start = len(self.frame)
        if start < len(chunk):
            self.after_cr = False
            if self._is_leading_comment(chunk, start, len(chunk)):
                self.discarding_comment = True
            else:
                self._append(chunk, start, len(chunk))


def _iter_sse(chunks: Iterator[bytes], limit: int) -> Iterator[str]:
    frames = _SSEFrames(limit)
    for chunk in chunks:
        yield from frames.feed(chunk)


async def _aiter_sse(chunks: AsyncIterator[bytes], limit: int) -> AsyncIterator[str]:
    frames = _SSEFrames(limit)
    active_exc: BaseException | None = None
    try:
        async for chunk in chunks:
            for frame in frames.feed(chunk):
                yield frame
    except BaseException as exc:
        active_exc = exc
        raise
    finally:
        aclose = getattr(chunks, "aclose", None)
        if aclose is not None:
            try:
                await aclose()
            except BaseException as close_err:
                if active_exc is None or (
                    not isinstance(close_err, (Exception, GeneratorExit))
                    and isinstance(active_exc, (Exception, GeneratorExit))
                ):
                    raise
                if active_exc.__cause__ is None and close_err is not active_exc:
                    active_exc.__cause__ = close_err


def _json_text(value: Any) -> str:
    if isinstance(value, Decimal):
        if not value.is_finite():
            raise ValueError("JSON numbers must be finite")
        return str(value)
    if isinstance(value, dict):
        fields = []
        for key, item in value.items():
            if not isinstance(key, str):
                # Match the standard encoder's supported non-string object keys.
                if not (key is None or isinstance(key, (int, float))):
                    raise TypeError("JSON object keys must be strings or scalar JSON values")
                key = json.dumps(key, allow_nan=False)
            fields.append(json.dumps(key, ensure_ascii=False) + ":" + _json_text(item))
        return "{" + ",".join(fields) + "}"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(_json_text(item) for item in value) + "]"
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def _encode_json(value: Any) -> bytes:
    try:
        # Preserve the standard encoder's behavior for ordinary request bodies.
        text = json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    except TypeError:
        text = _json_text(value)
    try:
        return text.encode()
    except UnicodeEncodeError:
        raise ValueError("Request body contains text that cannot be encoded as UTF-8") from None


try:
    from enum import StrEnum
except ImportError:  # Python 3.10
    from enum import Enum

    class StrEnum(str, Enum):
        __format__ = str.__format__


class Unset:
    def __bool__(self) -> Literal[False]:
        return False

    def __copy__(self) -> "Unset":
        return UNSET

    def __deepcopy__(self, memo: dict[int, Any]) -> "Unset":
        return UNSET


UNSET: Unset = Unset()

# The types that `httpx2.Client(files=)` can accept, copied from that library.
FileContent = IO[bytes] | bytes | str
FileTypes = (
    # (filename, file (or bytes), content_type)
    tuple[str | None, FileContent, str | None]
    # (filename, file (or bytes), content_type, headers)
    | tuple[str | None, FileContent, str | None, Mapping[str, str]]
)
RequestFiles = list[tuple[str, FileTypes]]


@define
class File:
    """Contains information for file uploads"""

    payload: BinaryIO
    file_name: str | None = None
    mime_type: str | None = None

    def to_tuple(self) -> FileTypes:
        """Return a tuple representation that httpx will accept for multipart/form-data"""
        return self.file_name, self.payload, self.mime_type


T = TypeVar("T")


@define
class Response(Generic[T]):
    """A response from an endpoint"""

    status_code: HTTPStatus | int
    content: bytes = field(repr=False)
    headers: MutableMapping[str, str] = field(repr=False)
    parsed: T | None = field(repr=False)


__all__ = ["UNSET", "File", "FileTypes", "RequestFiles", "Response", "Unset", "to_standard_json"]
