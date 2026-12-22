from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _validate_nonnegative_number, to_standard_json

T = TypeVar("T", bound="AmendRateRow")


@_attrs_define(repr=False)
class AmendRateRow:
    """One corrected rate.

    Attributes:
        class_ (str): The billable class.
        lane (str): The lane the rate is written against.
        micro_per_unit (float): The rate, in micro-units per unit. Finite and non-negative.
    """

    class_: str

    lane: str

    micro_per_unit: Decimal | float | int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_nonnegative_number(self.micro_per_unit, "micro_per_unit")

    def to_dict(self) -> dict[str, Any]:
        class_ = self.class_

        lane = self.lane

        _validate_nonnegative_number(self.micro_per_unit, "micro_per_unit")
        micro_per_unit = self.micro_per_unit

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["class"] = class_
        field_dict["lane"] = lane
        field_dict["micro_per_unit"] = micro_per_unit

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AmendRateRow.from_dict requires a mapping")
        d = dict(src_dict)
        class_ = d.pop("class")
        if not isinstance(class_, str):
            raise TypeError("Expected a string for class")

        lane = d.pop("lane")
        if not isinstance(lane, str):
            raise TypeError("Expected a string for lane")

        micro_per_unit = d.pop("micro_per_unit")
        _validate_nonnegative_number(micro_per_unit, "micro_per_unit")

        if cls is AmendRateRow:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            amend_rate_row = cls(
                class_,
                lane,
                micro_per_unit,
            )
        else:
            amend_rate_row = cls(
                class_=class_,
                lane=lane,
                micro_per_unit=micro_per_unit,
            )

        if d or cls is not AmendRateRow:
            amend_rate_row.additional_properties = d
        return amend_rate_row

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
