from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LiveStreamClose")


@_attrs_define(repr=False)
class LiveStreamClose:
    """Why the stream ended. The caller reconnects with `Last-Event-ID` set to the last event it read.

    Attributes:
        message (str): Core-written English; never parsed.
        reason (str): `slow_reader`: the reader took no event for the stream's longest wait while one page was queued
            ahead of it; `draining`: the node is shutting down; reconnect to it, or to another node; `unavailable`: the
            chain did not answer; reconnect to read on from the last event; `cursor_expired`: the stream's position is no
            longer retained; the events after it are lost
    """

    message: str

    reason: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        reason = self.reason

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["message"] = message
        field_dict["reason"] = reason

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LiveStreamClose.from_dict requires a mapping")
        d = dict(src_dict)
        message = d.pop("message")
        if not isinstance(message, str):
            raise TypeError("Expected a string for message")

        reason = d.pop("reason")
        if not isinstance(reason, str):
            raise TypeError("Expected a string for reason")

        if cls is LiveStreamClose:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            live_stream_close = cls(
                message,
                reason,
            )
        else:
            live_stream_close = cls(
                message=message,
                reason=reason,
            )

        if d or cls is not LiveStreamClose:
            live_stream_close.additional_properties = d
        return live_stream_close

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
