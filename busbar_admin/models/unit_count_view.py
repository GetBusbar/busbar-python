from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, to_standard_json

T = TypeVar("T", bound="UnitCountView")


@_attrs_define(repr=False)
class UnitCountView:
    """One unit's count in a usage view: the unit's name as its plane declares it and its exact
    count.

        Attributes:
            count (float): The unit's count, an exact scale-6 decimal quantity.
            unit (str): The unit's name, as the plane that ledgers it declares it.
    """

    count: Decimal | float | int

    unit: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        unit = self.unit

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["count"] = count
        field_dict["unit"] = unit

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitCountView.from_dict requires a mapping")
        d = dict(src_dict)
        count = d.pop("count")
        if not isinstance(count, _JSON_NUMBER_TYPES) or isinstance(count, bool):
            raise TypeError("Expected a number for count")

        unit = d.pop("unit")
        if not isinstance(unit, str):
            raise TypeError("Expected a string for unit")

        if cls is UnitCountView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_count_view = cls(
                count,
                unit,
            )
        else:
            unit_count_view = cls(
                count=count,
                unit=unit,
            )

        if d or cls is not UnitCountView:
            unit_count_view.additional_properties = d
        return unit_count_view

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
