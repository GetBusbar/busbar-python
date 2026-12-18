from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, to_standard_json

T = TypeVar("T", bound="ClassUsage")


@_attrs_define(repr=False)
class ClassUsage:
    """One plane-declared class's consumption on a usage row: its raw count and its cost.

    NEW IN 1.6.0 (1.5.5's usage rows carried the token split alone, and 1.5.5 served no plane that
    declares a class of its own): carried on every row that ledgers one. `cost` is in the same MICRO-units
    as [`UsageBreakdown::spend_micros`], priced by the same rate card in force at the row's instant, and is
    part of that row's `spend_micros`, never added to it a second time.

        Attributes:
            cost (int): What the rate card in force priced that count at, in micro-units (1e-6 of the cost unit), as a
                JSON integer truncated toward zero from this class's own exact sum.
            count (float): The raw count the plane's ledger lines recorded under the class.
    """

    cost: int

    count: Decimal | float | int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.cost, int) or isinstance(self.cost, bool):
            raise TypeError("Expected an integer for cost")
        if self.cost < -9223372036854775808:
            raise ValueError("cost must be >= -9223372036854775808")
        if self.cost > 9223372036854775807:
            raise ValueError("cost must be <= 9223372036854775807")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.cost, int) or isinstance(self.cost, bool):
            raise TypeError("Expected an integer for cost")
        if self.cost < -9223372036854775808:
            raise ValueError("cost must be >= -9223372036854775808")
        if self.cost > 9223372036854775807:
            raise ValueError("cost must be <= 9223372036854775807")
        cost = self.cost

        count = self.count

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["cost"] = cost
        field_dict["count"] = count

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ClassUsage.from_dict requires a mapping")
        d = dict(src_dict)
        cost = d.pop("cost")
        if not isinstance(cost, int) or isinstance(cost, bool):
            raise TypeError("Expected an integer for cost")
        if cost < -9223372036854775808:
            raise ValueError("cost must be >= -9223372036854775808")
        if cost > 9223372036854775807:
            raise ValueError("cost must be <= 9223372036854775807")

        count = d.pop("count")
        if not isinstance(count, _JSON_NUMBER_TYPES) or isinstance(count, bool):
            raise TypeError("Expected a number for count")

        if cls is ClassUsage:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            class_usage = cls(
                cost,
                count,
            )
        else:
            class_usage = cls(
                cost=cost,
                count=count,
            )

        if d or cls is not ClassUsage:
            class_usage.additional_properties = d
        return class_usage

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
