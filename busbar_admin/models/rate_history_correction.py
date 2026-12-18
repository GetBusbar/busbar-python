from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="RateHistoryCorrection")


def _parse_until_ms(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for until_ms")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class RateHistoryCorrection:
    """A correction, as stored.

    Attributes:
        from_ms (int): The corrected window's start, inclusive, in milliseconds since the epoch.
        reason_sha256 (str): The SHA-256 of the stated reason, as stored (the text itself is not kept).
        until_ms (int | None | Unset): The corrected window's end, exclusive, in milliseconds since the epoch.
    """

    from_ms: int

    reason_sha256: str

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

        reason_sha256 = self.reason_sha256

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
        field_dict["reason_sha256"] = reason_sha256
        if not isinstance(until_ms, Unset):
            field_dict["until_ms"] = until_ms

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryCorrection.from_dict requires a mapping")
        d = dict(src_dict)
        from_ms = d.pop("from_ms")
        if not isinstance(from_ms, int) or isinstance(from_ms, bool):
            raise TypeError("Expected an integer for from_ms")
        if from_ms < 0:
            raise ValueError("from_ms must be >= 0")
        if from_ms > 18446744073709551615:
            raise ValueError("from_ms must be <= 18446744073709551615")

        reason_sha256 = d.pop("reason_sha256")
        if not isinstance(reason_sha256, str):
            raise TypeError("Expected a string for reason_sha256")

        until_ms = _parse_until_ms(d.pop("until_ms", UNSET))

        if not isinstance(until_ms, Unset) and until_ms is not None:
            if not isinstance(until_ms, int) or isinstance(until_ms, bool):
                raise TypeError("Expected an integer for until_ms")
            if until_ms < 0:
                raise ValueError("until_ms must be >= 0")
            if until_ms > 18446744073709551615:
                raise ValueError("until_ms must be <= 18446744073709551615")

        if cls is RateHistoryCorrection:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_correction = cls(
                from_ms,
                reason_sha256,
                until_ms,
            )
        else:
            rate_history_correction = cls(
                from_ms=from_ms,
                reason_sha256=reason_sha256,
                until_ms=until_ms,
            )

        if d or cls is not RateHistoryCorrection:
            rate_history_correction.additional_properties = d
        return rate_history_correction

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
