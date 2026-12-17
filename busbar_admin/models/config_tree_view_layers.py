from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.config_tree_view_layers_additional_property import ConfigTreeViewLayersAdditionalProperty


T = TypeVar("T", bound="ConfigTreeViewLayers")


@_attrs_define(repr=False)
class ConfigTreeViewLayers:
    """declared: `base` and/or `overlay`, each {state, source, digest, sections} (`overlay` adds `version`), or {state,
    reason} when not served

    """

    additional_properties: dict[str, ConfigTreeViewLayersAdditionalProperty] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigTreeViewLayers.from_dict requires a mapping")
        d = dict(src_dict)
        config_tree_view_layers = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ConfigTreeViewLayersAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        config_tree_view_layers.additional_properties = additional_properties
        return config_tree_view_layers

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ConfigTreeViewLayersAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ConfigTreeViewLayersAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_tree_view_layers_additional_property import ConfigTreeViewLayersAdditionalProperty
