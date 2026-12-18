from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="InfoWarning")


@_attrs_define(repr=False)
class InfoWarning:
    """One `InfoView.warnings` entry.

    Attributes:
        code (str): What the warning is, an extensible set: `overlay_ignored` (booted with `--config-only`:
            the persisted config overlay was not merged; a later reload or apply re-merges it).
        message (str): Core-written English for an operator; never parsed.
        since_ms (int): Epoch milliseconds since the condition holds.
    """

    code: str

    message: str

    since_ms: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.since_ms, int) or isinstance(self.since_ms, bool):
            raise TypeError("Expected an integer for since_ms")
        if self.since_ms < 0:
            raise ValueError("since_ms must be >= 0")
        if self.since_ms > 18446744073709551615:
            raise ValueError("since_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        if not isinstance(self.since_ms, int) or isinstance(self.since_ms, bool):
            raise TypeError("Expected an integer for since_ms")
        if self.since_ms < 0:
            raise ValueError("since_ms must be >= 0")
        if self.since_ms > 18446744073709551615:
            raise ValueError("since_ms must be <= 18446744073709551615")
        since_ms = self.since_ms

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["code"] = code
        field_dict["message"] = message
        field_dict["since_ms"] = since_ms

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InfoWarning.from_dict requires a mapping")
        d = dict(src_dict)
        code = d.pop("code")
        if not isinstance(code, str):
            raise TypeError("Expected a string for code")

        message = d.pop("message")
        if not isinstance(message, str):
            raise TypeError("Expected a string for message")

        since_ms = d.pop("since_ms")
        if not isinstance(since_ms, int) or isinstance(since_ms, bool):
            raise TypeError("Expected an integer for since_ms")
        if since_ms < 0:
            raise ValueError("since_ms must be >= 0")
        if since_ms > 18446744073709551615:
            raise ValueError("since_ms must be <= 18446744073709551615")

        if cls is InfoWarning:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            info_warning = cls(
                code,
                message,
                since_ms,
            )
        else:
            info_warning = cls(
                code=code,
                message=message,
                since_ms=since_ms,
            )

        if d or cls is not InfoWarning:
            info_warning.additional_properties = d
        return info_warning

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
