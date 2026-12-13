from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PlaneFactsServed")


@_attrs_define(repr=False)
class PlaneFactsServed:
    """One operation class a plane serves one level down.

    Attributes:
        op (str):
        name (str):
    """

    op: str

    name: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        op = self.op

        name = self.name

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["op"] = op
        field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PlaneFactsServed.from_dict requires a mapping")
        d = dict(src_dict)
        op = d.pop("op")

        name = d.pop("name")

        if cls is PlaneFactsServed:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plane_facts_served = cls(
                op,
                name,
            )
        else:
            plane_facts_served = cls(
                op=op,
                name=name,
            )

        if d or cls is not PlaneFactsServed:
            plane_facts_served.additional_properties = d
        return plane_facts_served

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
