from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0FactsBillableClassesItem")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0FactsBillableClassesItem:
    """
    Attributes:
        class_ (str):
        family (str):
    """

    class_: str

    family: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_ = self.class_

        family = self.family

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["class"] = class_
        field_dict["family"] = family

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0FactsBillableClassesItem.from_dict requires a mapping")
        d = dict(src_dict)
        class_ = d.pop("class")
        if not isinstance(class_, str):
            raise TypeError("Expected a string for class")

        family = d.pop("family")
        if not isinstance(family, str):
            raise TypeError("Expected a string for family")

        if cls is DescribeRuntimeType0PlaneType0FactsBillableClassesItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0_facts_billable_classes_item = cls(
                class_,
                family,
            )
        else:
            describe_runtime_type_0_plane_type_0_facts_billable_classes_item = cls(
                class_=class_,
                family=family,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0FactsBillableClassesItem:
            describe_runtime_type_0_plane_type_0_facts_billable_classes_item.additional_properties = d
        return describe_runtime_type_0_plane_type_0_facts_billable_classes_item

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
