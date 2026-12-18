from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.unit_usage_classes import UnitUsageClasses


T = TypeVar("T", bound="UnitUsage")


@_attrs_define(repr=False)
class UnitUsage:
    """What a unit used.

    Attributes:
        classes (UnitUsageClasses): Counts by class, as exact decimal text.
        fee_count (int): How many request fees were charged.
    """

    classes: UnitUsageClasses

    fee_count: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.fee_count, int) or isinstance(self.fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if self.fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if self.fee_count > 4294967295:
            raise ValueError("fee_count must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        classes = self.classes.to_dict()

        if not isinstance(self.fee_count, int) or isinstance(self.fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if self.fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if self.fee_count > 4294967295:
            raise ValueError("fee_count must be <= 4294967295")
        fee_count = self.fee_count

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["classes"] = classes
        field_dict["fee_count"] = fee_count

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitUsage.from_dict requires a mapping")
        d = dict(src_dict)
        classes = UnitUsageClasses.from_dict(d.pop("classes"))

        fee_count = d.pop("fee_count")
        if not isinstance(fee_count, int) or isinstance(fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if fee_count > 4294967295:
            raise ValueError("fee_count must be <= 4294967295")

        if cls is UnitUsage:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_usage = cls(
                classes,
                fee_count,
            )
        else:
            unit_usage = cls(
                classes=classes,
                fee_count=fee_count,
            )

        if d or cls is not UnitUsage:
            unit_usage.additional_properties = d
        return unit_usage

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.unit_usage_classes import UnitUsageClasses
