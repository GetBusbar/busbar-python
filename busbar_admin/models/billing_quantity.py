from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="BillingQuantity")


@_attrs_define(repr=False)
class BillingQuantity:
    """One selected source, including a known zero.

    Attributes:
        count (str): Exact decimal quantity.
        source (str): `reported`, `floor` or `estimated`.
    """

    count: str

    source: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        source = self.source

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["count"] = count
        field_dict["source"] = source

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BillingQuantity.from_dict requires a mapping")
        d = dict(src_dict)
        count = d.pop("count")
        if not isinstance(count, str):
            raise TypeError("Expected a string for count")

        source = d.pop("source")
        if not isinstance(source, str):
            raise TypeError("Expected a string for source")

        if cls is BillingQuantity:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            billing_quantity = cls(
                count,
                source,
            )
        else:
            billing_quantity = cls(
                count=count,
                source=source,
            )

        if d or cls is not BillingQuantity:
            billing_quantity.additional_properties = d
        return billing_quantity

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
