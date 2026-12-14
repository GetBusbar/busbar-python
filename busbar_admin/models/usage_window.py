from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UsageWindow")


@_attrs_define(repr=False)
class UsageWindow:
    """A metering window: `[start, end)` epoch seconds.

    Attributes:
        end (int):
        start (int):
    """

    end: int

    start: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        end = self.end

        start = self.start

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["end"] = end
        field_dict["start"] = start

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UsageWindow.from_dict requires a mapping")
        d = dict(src_dict)
        end = d.pop("end")
        if not isinstance(end, int) or isinstance(end, bool):
            raise TypeError("Expected an integer for end")

        start = d.pop("start")
        if not isinstance(start, int) or isinstance(start, bool):
            raise TypeError("Expected an integer for start")

        if cls is UsageWindow:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            usage_window = cls(
                end,
                start,
            )
        else:
            usage_window = cls(
                end=end,
                start=start,
            )

        if d or cls is not UsageWindow:
            usage_window.additional_properties = d
        return usage_window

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
