from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.put_config_settings_config_settings_replacement_plugin_rate_cards_type_0_additional_property import (
        PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty,
    )


T = TypeVar("T", bound="PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0")


@_attrs_define(repr=False)
class PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0:
    """Exact common measurement rates by plugin kind, actual configured namespace, and declared class. Integer or decimal-
    string micro-units per quantity; missing rates remain unpriced. The whole map is replaced when supplied, including
    an empty map to clear it.

    """

    additional_properties: dict[
        str, PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError(
                "PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0.from_dict requires a mapping"
            )
        d = dict(src_dict)
        put_config_settings_config_settings_replacement_plugin_rate_cards_type_0 = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty.from_dict(prop_dict)
            )

            additional_properties[prop_name] = additional_property

        put_config_settings_config_settings_replacement_plugin_rate_cards_type_0.additional_properties = (
            additional_properties
        )
        return put_config_settings_config_settings_replacement_plugin_rate_cards_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_config_settings_replacement_plugin_rate_cards_type_0_additional_property import (
    PutConfigSettingsConfigSettingsReplacementPluginRateCardsType0AdditionalProperty,
)
