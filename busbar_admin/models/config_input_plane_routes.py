from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.config_input_plane_route import ConfigInputPlaneRoute


T = TypeVar("T", bound="ConfigInputPlaneRoutes")

_PROPERTY_NAME_PATTERN = re.compile("^[0-9]+$")


def _validate_property_name(key: str) -> None:
    if not isinstance(key, str):
        raise TypeError("Property names for ConfigInputPlaneRoutes must be strings")
    if _PROPERTY_NAME_PATTERN.fullmatch(key) is None:
        raise ValueError("Invalid property name for ConfigInputPlaneRoutes")


@_attrs_define(repr=False)
class ConfigInputPlaneRoutes:
    """Core-owned routes under each configured plane instance. Permissions apply only to the named instance and route id."""

    additional_properties: dict[str, ConfigInputPlaneRoute] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            _validate_property_name(prop_name)
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputPlaneRoutes.from_dict requires a mapping")
        d = dict(src_dict)
        config_input_plane_routes = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            _validate_property_name(prop_name)
            additional_property = ConfigInputPlaneRoute.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        config_input_plane_routes.additional_properties = additional_properties
        return config_input_plane_routes

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ConfigInputPlaneRoute:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ConfigInputPlaneRoute) -> None:
        _validate_property_name(key)
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_input_plane_route import ConfigInputPlaneRoute
