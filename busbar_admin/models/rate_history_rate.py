from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="RateHistoryRate")


def _parse_nanos_per_unit(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for nanos_per_unit")
    return cast("None | str", data)


@_attrs_define(repr=False)
class RateHistoryRate:
    """One class's rate.

    Attributes:
        class_ (str): The billable class.
        micro_per_unit (str): The rate as stored, in micro-units of the cost unit per unit of the class, as exact
            decimal text: it reads back to the stored figure exactly.
        nanos_per_unit (None | str): The rate the rate card prices with, in nano-units of the cost unit per unit of the
            class, as
            decimal text. Null: the stored figure is finer than one nano-unit, so the rate card cannot
            hold it and refuses to price the class.
    """

    class_: str

    micro_per_unit: str

    nanos_per_unit: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_ = self.class_

        micro_per_unit = self.micro_per_unit

        nanos_per_unit: None | str
        nanos_per_unit = self.nanos_per_unit

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["class"] = class_
        field_dict["micro_per_unit"] = micro_per_unit
        field_dict["nanos_per_unit"] = nanos_per_unit

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryRate.from_dict requires a mapping")
        d = dict(src_dict)
        class_ = d.pop("class")
        if not isinstance(class_, str):
            raise TypeError("Expected a string for class")

        micro_per_unit = d.pop("micro_per_unit")
        if not isinstance(micro_per_unit, str):
            raise TypeError("Expected a string for micro_per_unit")

        nanos_per_unit = _parse_nanos_per_unit(d.pop("nanos_per_unit"))

        if cls is RateHistoryRate:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_rate = cls(
                class_,
                micro_per_unit,
                nanos_per_unit,
            )
        else:
            rate_history_rate = cls(
                class_=class_,
                micro_per_unit=micro_per_unit,
                nanos_per_unit=nanos_per_unit,
            )

        if d or cls is not RateHistoryRate:
            rate_history_rate.additional_properties = d
        return rate_history_rate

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
