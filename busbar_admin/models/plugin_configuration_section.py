from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="PluginConfigurationSection")


@_attrs_define(repr=False)
class PluginConfigurationSection:
    """
    Attributes:
        consumed (bool):
        declaring (bool):
        name (str):
        required (bool):
        selects (bool):
    """

    consumed: bool

    declaring: bool

    name: str

    required: bool

    selects: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        consumed = self.consumed

        declaring = self.declaring

        name = self.name

        required = self.required

        selects = self.selects

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["consumed"] = consumed
        field_dict["declaring"] = declaring
        field_dict["name"] = name
        field_dict["required"] = required
        field_dict["selects"] = selects

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginConfigurationSection.from_dict requires a mapping")
        d = dict(src_dict)
        consumed = d.pop("consumed")
        if not isinstance(consumed, bool):
            raise TypeError("Expected a boolean for consumed")

        declaring = d.pop("declaring")
        if not isinstance(declaring, bool):
            raise TypeError("Expected a boolean for declaring")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        required = d.pop("required")
        if not isinstance(required, bool):
            raise TypeError("Expected a boolean for required")

        selects = d.pop("selects")
        if not isinstance(selects, bool):
            raise TypeError("Expected a boolean for selects")

        if cls is PluginConfigurationSection:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_configuration_section = cls(
                consumed,
                declaring,
                name,
                required,
                selects,
            )
        else:
            plugin_configuration_section = cls(
                consumed=consumed,
                declaring=declaring,
                name=name,
                required=required,
                selects=selects,
            )

        if d or cls is not PluginConfigurationSection:
            plugin_configuration_section.additional_properties = d
        return plugin_configuration_section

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
