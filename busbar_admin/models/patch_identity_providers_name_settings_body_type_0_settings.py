from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PatchIdentityProvidersNameSettingsBodyType0Settings")


@_attrs_define(repr=False)
class PatchIdentityProvidersNameSettingsBodyType0Settings:
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = dict(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PatchIdentityProvidersNameSettingsBodyType0Settings.from_dict requires a mapping")
        d = dict(src_dict)
        patch_identity_providers_name_settings_body_type_0_settings = cls()

        patch_identity_providers_name_settings_body_type_0_settings.additional_properties = d
        return patch_identity_providers_name_settings_body_type_0_settings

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
