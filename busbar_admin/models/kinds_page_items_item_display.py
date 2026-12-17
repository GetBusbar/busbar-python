from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="KindsPageItemsItemDisplay")


@_attrs_define(repr=False)
class KindsPageItemsItemDisplay:
    """
    Attributes:
        description (str):
        label (str):
        plural (str):
    """

    description: str

    label: str

    plural: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        label = self.label

        plural = self.plural

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["description"] = description
        field_dict["label"] = label
        field_dict["plural"] = plural

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KindsPageItemsItemDisplay.from_dict requires a mapping")
        d = dict(src_dict)
        description = d.pop("description")
        if not isinstance(description, str):
            raise TypeError("Expected a string for description")

        label = d.pop("label")
        if not isinstance(label, str):
            raise TypeError("Expected a string for label")

        plural = d.pop("plural")
        if not isinstance(plural, str):
            raise TypeError("Expected a string for plural")

        if cls is KindsPageItemsItemDisplay:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            kinds_page_items_item_display = cls(
                description,
                label,
                plural,
            )
        else:
            kinds_page_items_item_display = cls(
                description=description,
                label=label,
                plural=plural,
            )

        if d or cls is not KindsPageItemsItemDisplay:
            kinds_page_items_item_display.additional_properties = d
        return kinds_page_items_item_display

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
