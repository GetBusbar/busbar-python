from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.patch_hooks_name_settings_body_type_1_edit import PatchHooksNameSettingsBodyType1Edit
    from ..models.patch_hooks_name_settings_body_type_1_settings import PatchHooksNameSettingsBodyType1Settings


T = TypeVar("T", bound="PatchHooksNameSettingsBodyType1")


@_attrs_define(repr=False)
class PatchHooksNameSettingsBodyType1:
    """
    Attributes:
        edit (PatchHooksNameSettingsBodyType1Edit):
        settings (PatchHooksNameSettingsBodyType1Settings | Unset):
    """

    edit: PatchHooksNameSettingsBodyType1Edit

    settings: PatchHooksNameSettingsBodyType1Settings | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.settings, Unset):
            raise ValueError("PatchHooksNameSettingsBodyType1 cannot include 'settings'")
        for _forbidden in ["settings"]:
            if _forbidden in self.additional_properties:
                raise ValueError("PatchHooksNameSettingsBodyType1 cannot include " + repr(_forbidden))

    def to_dict(self) -> dict[str, Any]:
        edit = self.edit.to_dict()

        if not isinstance(self.settings, Unset):
            raise ValueError("PatchHooksNameSettingsBodyType1 cannot include 'settings'")
        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        for _forbidden in ["settings"]:
            if _forbidden in self.additional_properties:
                raise ValueError("PatchHooksNameSettingsBodyType1 cannot include " + repr(_forbidden))

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["edit"] = edit
        if not isinstance(settings, Unset):
            field_dict["settings"] = settings

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PatchHooksNameSettingsBodyType1.from_dict requires a mapping")
        d = dict(src_dict)
        if "settings" in d:
            raise ValueError("PatchHooksNameSettingsBodyType1 cannot include 'settings'")
        edit = PatchHooksNameSettingsBodyType1Edit.from_dict(d.pop("edit"))

        _settings = d.pop("settings", UNSET)
        settings: PatchHooksNameSettingsBodyType1Settings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = PatchHooksNameSettingsBodyType1Settings.from_dict(_settings)

        if cls is PatchHooksNameSettingsBodyType1:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            patch_hooks_name_settings_body_type_1 = cls(
                edit,
                settings,
            )
        else:
            patch_hooks_name_settings_body_type_1 = cls(
                edit=edit,
                settings=settings,
            )

        if d or cls is not PatchHooksNameSettingsBodyType1:
            patch_hooks_name_settings_body_type_1.additional_properties = d
        return patch_hooks_name_settings_body_type_1

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        if key in ["settings"]:
            raise ValueError("PatchHooksNameSettingsBodyType1 cannot include " + repr(key))
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.patch_hooks_name_settings_body_type_1_edit import PatchHooksNameSettingsBodyType1Edit
from ..models.patch_hooks_name_settings_body_type_1_settings import PatchHooksNameSettingsBodyType1Settings
