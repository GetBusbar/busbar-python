from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PlaneFactsClass")


@_attrs_define(repr=False)
class PlaneFactsClass:
    """One billable class a plane ledgers.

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

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PlaneFactsClass.from_dict requires a mapping")
        d = dict(src_dict)
        class_ = d.pop("class")

        family = d.pop("family")

        if cls is PlaneFactsClass:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plane_facts_class = cls(
                class_,
                family,
            )
        else:
            plane_facts_class = cls(
                class_=class_,
                family=family,
            )

        if d or cls is not PlaneFactsClass:
            plane_facts_class.additional_properties = d
        return plane_facts_class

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
