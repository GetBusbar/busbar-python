from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitTiming")


def _parse_queue_us(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for queue_us")
    return cast("int | None", data)


def _parse_total_us(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for total_us")
    return cast("int | None", data)


def _parse_ttft_us(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for ttft_us")
    return cast("int | None", data)


@_attrs_define(repr=False)
class UnitTiming:
    """A unit's timing, in microseconds; a member is null when it was not measured.

    Attributes:
        queue_us (int | None): Queueing, under hot-path tracing only.
        total_us (int | None): Until the last frame was handed over.
        ttft_us (int | None): To the first body write.
    """

    queue_us: int | None

    total_us: int | None

    ttft_us: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.queue_us is not None:
            if not isinstance(self.queue_us, int) or isinstance(self.queue_us, bool):
                raise TypeError("Expected an integer for queue_us")
            if self.queue_us < 0:
                raise ValueError("queue_us must be >= 0")
            if self.queue_us > 18446744073709551615:
                raise ValueError("queue_us must be <= 18446744073709551615")
        if self.total_us is not None:
            if not isinstance(self.total_us, int) or isinstance(self.total_us, bool):
                raise TypeError("Expected an integer for total_us")
            if self.total_us < 0:
                raise ValueError("total_us must be >= 0")
            if self.total_us > 18446744073709551615:
                raise ValueError("total_us must be <= 18446744073709551615")
        if self.ttft_us is not None:
            if not isinstance(self.ttft_us, int) or isinstance(self.ttft_us, bool):
                raise TypeError("Expected an integer for ttft_us")
            if self.ttft_us < 0:
                raise ValueError("ttft_us must be >= 0")
            if self.ttft_us > 18446744073709551615:
                raise ValueError("ttft_us must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if self.queue_us is not None:
            if not isinstance(self.queue_us, int) or isinstance(self.queue_us, bool):
                raise TypeError("Expected an integer for queue_us")
            if self.queue_us < 0:
                raise ValueError("queue_us must be >= 0")
            if self.queue_us > 18446744073709551615:
                raise ValueError("queue_us must be <= 18446744073709551615")
        queue_us: int | None
        queue_us = self.queue_us

        if self.total_us is not None:
            if not isinstance(self.total_us, int) or isinstance(self.total_us, bool):
                raise TypeError("Expected an integer for total_us")
            if self.total_us < 0:
                raise ValueError("total_us must be >= 0")
            if self.total_us > 18446744073709551615:
                raise ValueError("total_us must be <= 18446744073709551615")
        total_us: int | None
        total_us = self.total_us

        if self.ttft_us is not None:
            if not isinstance(self.ttft_us, int) or isinstance(self.ttft_us, bool):
                raise TypeError("Expected an integer for ttft_us")
            if self.ttft_us < 0:
                raise ValueError("ttft_us must be >= 0")
            if self.ttft_us > 18446744073709551615:
                raise ValueError("ttft_us must be <= 18446744073709551615")
        ttft_us: int | None
        ttft_us = self.ttft_us

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["queue_us"] = queue_us
        field_dict["total_us"] = total_us
        field_dict["ttft_us"] = ttft_us

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitTiming.from_dict requires a mapping")
        d = dict(src_dict)

        queue_us = _parse_queue_us(d.pop("queue_us"))

        if queue_us is not None:
            if not isinstance(queue_us, int) or isinstance(queue_us, bool):
                raise TypeError("Expected an integer for queue_us")
            if queue_us < 0:
                raise ValueError("queue_us must be >= 0")
            if queue_us > 18446744073709551615:
                raise ValueError("queue_us must be <= 18446744073709551615")

        total_us = _parse_total_us(d.pop("total_us"))

        if total_us is not None:
            if not isinstance(total_us, int) or isinstance(total_us, bool):
                raise TypeError("Expected an integer for total_us")
            if total_us < 0:
                raise ValueError("total_us must be >= 0")
            if total_us > 18446744073709551615:
                raise ValueError("total_us must be <= 18446744073709551615")

        ttft_us = _parse_ttft_us(d.pop("ttft_us"))

        if ttft_us is not None:
            if not isinstance(ttft_us, int) or isinstance(ttft_us, bool):
                raise TypeError("Expected an integer for ttft_us")
            if ttft_us < 0:
                raise ValueError("ttft_us must be >= 0")
            if ttft_us > 18446744073709551615:
                raise ValueError("ttft_us must be <= 18446744073709551615")

        if cls is UnitTiming:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_timing = cls(
                queue_us,
                total_us,
                ttft_us,
            )
        else:
            unit_timing = cls(
                queue_us=queue_us,
                total_us=total_us,
                ttft_us=ttft_us,
            )

        if d or cls is not UnitTiming:
            unit_timing.additional_properties = d
        return unit_timing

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
