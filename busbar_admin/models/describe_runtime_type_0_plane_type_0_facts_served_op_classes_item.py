from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0FactsServedOpClassesItem")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0FactsServedOpClassesItem:
    """
    Attributes:
        name (str):
        op (str):
    """

    name: str

    op: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        op = self.op

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["name"] = name
        field_dict["op"] = op

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0FactsServedOpClassesItem.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        op = d.pop("op")
        if not isinstance(op, str):
            raise TypeError("Expected a string for op")

        if cls is DescribeRuntimeType0PlaneType0FactsServedOpClassesItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0_facts_served_op_classes_item = cls(
                name,
                op,
            )
        else:
            describe_runtime_type_0_plane_type_0_facts_served_op_classes_item = cls(
                name=name,
                op=op,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0FactsServedOpClassesItem:
            describe_runtime_type_0_plane_type_0_facts_served_op_classes_item.additional_properties = d
        return describe_runtime_type_0_plane_type_0_facts_served_op_classes_item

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
