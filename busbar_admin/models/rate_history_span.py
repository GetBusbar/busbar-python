from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="RateHistorySpan")


def _parse_until_ms(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for until_ms")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class RateHistorySpan:
    """A span of instants, start inclusive, end exclusive.

    Attributes:
        from_ms (int): The first instant, inclusive, in milliseconds since the epoch.
        until_ms (int | None | Unset): The first instant after it, exclusive, in milliseconds since the epoch. Absent:
            open,
            the rate card in force now and from now on until another entry is written.
    """

    from_ms: int

    until_ms: int | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.from_ms, int) or isinstance(self.from_ms, bool):
            raise TypeError("Expected an integer for from_ms")
        if self.from_ms < 0:
            raise ValueError("from_ms must be >= 0")
        if self.from_ms > 18446744073709551615:
            raise ValueError("from_ms must be <= 18446744073709551615")
        if not isinstance(self.until_ms, Unset) and self.until_ms is not None:
            if not isinstance(self.until_ms, int) or isinstance(self.until_ms, bool):
                raise TypeError("Expected an integer for until_ms")
            if self.until_ms < 0:
                raise ValueError("until_ms must be >= 0")
            if self.until_ms > 18446744073709551615:
                raise ValueError("until_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.from_ms, int) or isinstance(self.from_ms, bool):
            raise TypeError("Expected an integer for from_ms")
        if self.from_ms < 0:
            raise ValueError("from_ms must be >= 0")
        if self.from_ms > 18446744073709551615:
            raise ValueError("from_ms must be <= 18446744073709551615")
        from_ms = self.from_ms

        if not isinstance(self.until_ms, Unset) and self.until_ms is not None:
            if not isinstance(self.until_ms, int) or isinstance(self.until_ms, bool):
                raise TypeError("Expected an integer for until_ms")
            if self.until_ms < 0:
                raise ValueError("until_ms must be >= 0")
            if self.until_ms > 18446744073709551615:
                raise ValueError("until_ms must be <= 18446744073709551615")
        until_ms: int | None | Unset
        if isinstance(self.until_ms, Unset):
            until_ms = UNSET
        else:
            until_ms = self.until_ms

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["from_ms"] = from_ms
        if not isinstance(until_ms, Unset):
            field_dict["until_ms"] = until_ms

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistorySpan.from_dict requires a mapping")
        d = dict(src_dict)
        from_ms = d.pop("from_ms")
        if not isinstance(from_ms, int) or isinstance(from_ms, bool):
            raise TypeError("Expected an integer for from_ms")
        if from_ms < 0:
            raise ValueError("from_ms must be >= 0")
        if from_ms > 18446744073709551615:
            raise ValueError("from_ms must be <= 18446744073709551615")

        until_ms = _parse_until_ms(d.pop("until_ms", UNSET))

        if not isinstance(until_ms, Unset) and until_ms is not None:
            if not isinstance(until_ms, int) or isinstance(until_ms, bool):
                raise TypeError("Expected an integer for until_ms")
            if until_ms < 0:
                raise ValueError("until_ms must be >= 0")
            if until_ms > 18446744073709551615:
                raise ValueError("until_ms must be <= 18446744073709551615")

        if cls is RateHistorySpan:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_span = cls(
                from_ms,
                until_ms,
            )
        else:
            rate_history_span = cls(
                from_ms=from_ms,
                until_ms=until_ms,
            )

        if d or cls is not RateHistorySpan:
            rate_history_span.additional_properties = d
        return rate_history_span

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
