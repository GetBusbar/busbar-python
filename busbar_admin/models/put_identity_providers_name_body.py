from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PutIdentityProvidersNameBody")


@_attrs_define(repr=False)
class PutIdentityProvidersNameBody:
    """One `identity-providers:` DEFINITION, exactly as config.yaml spells it (`{module, settings, ...}`). Parsed into the
    section's `deny_unknown_fields` config struct, so an unknown key is the same loud reject the file would give. The
    accepted shape is the config file's own, documented in the configuration reference; it is not restated here because
    several of its types parse a wire shape that does not match their field layout.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = dict(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutIdentityProvidersNameBody.from_dict requires a mapping")
        d = dict(src_dict)
        put_identity_providers_name_body = cls()

        put_identity_providers_name_body.additional_properties = d
        return put_identity_providers_name_body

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
