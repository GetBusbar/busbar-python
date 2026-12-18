from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitCapView")


@_attrs_define(repr=False)
class UnitCapView:
    """One count cap of a bucket in a usage view: the unit it caps and the cap per window.

    Attributes:
        cap (int): The cap per window, in whole units.
        unit (str): The capped unit's name, as the limit names it.
    """

    cap: int

    unit: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.cap, int) or isinstance(self.cap, bool):
            raise TypeError("Expected an integer for cap")
        if self.cap < 0:
            raise ValueError("cap must be >= 0")
        if self.cap > 18446744073709551615:
            raise ValueError("cap must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.cap, int) or isinstance(self.cap, bool):
            raise TypeError("Expected an integer for cap")
        if self.cap < 0:
            raise ValueError("cap must be >= 0")
        if self.cap > 18446744073709551615:
            raise ValueError("cap must be <= 18446744073709551615")
        cap = self.cap

        unit = self.unit

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["cap"] = cap
        field_dict["unit"] = unit

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitCapView.from_dict requires a mapping")
        d = dict(src_dict)
        cap = d.pop("cap")
        if not isinstance(cap, int) or isinstance(cap, bool):
            raise TypeError("Expected an integer for cap")
        if cap < 0:
            raise ValueError("cap must be >= 0")
        if cap > 18446744073709551615:
            raise ValueError("cap must be <= 18446744073709551615")

        unit = d.pop("unit")
        if not isinstance(unit, str):
            raise TypeError("Expected a string for unit")

        if cls is UnitCapView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_cap_view = cls(
                cap,
                unit,
            )
        else:
            unit_cap_view = cls(
                cap=cap,
                unit=unit,
            )

        if d or cls is not UnitCapView:
            unit_cap_view.additional_properties = d
        return unit_cap_view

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
