from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.patch_hooks_name_settings_body_type_0_edit import PatchHooksNameSettingsBodyType0Edit
    from ..models.patch_hooks_name_settings_body_type_0_settings import PatchHooksNameSettingsBodyType0Settings


T = TypeVar("T", bound="PatchHooksNameSettingsBodyType0")


@_attrs_define(repr=False)
class PatchHooksNameSettingsBodyType0:
    """
    Attributes:
        settings (PatchHooksNameSettingsBodyType0Settings):
        edit (PatchHooksNameSettingsBodyType0Edit | Unset):
    """

    settings: PatchHooksNameSettingsBodyType0Settings

    edit: PatchHooksNameSettingsBodyType0Edit | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.edit, Unset):
            raise ValueError("PatchHooksNameSettingsBodyType0 cannot include 'edit'")
        for _forbidden in ["edit"]:
            if _forbidden in self.additional_properties:
                raise ValueError("PatchHooksNameSettingsBodyType0 cannot include " + repr(_forbidden))

    def to_dict(self) -> dict[str, Any]:
        settings = self.settings.to_dict()

        if not isinstance(self.edit, Unset):
            raise ValueError("PatchHooksNameSettingsBodyType0 cannot include 'edit'")
        edit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.edit, Unset):
            edit = self.edit.to_dict()

        for _forbidden in ["edit"]:
            if _forbidden in self.additional_properties:
                raise ValueError("PatchHooksNameSettingsBodyType0 cannot include " + repr(_forbidden))

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["settings"] = settings
        if not isinstance(edit, Unset):
            field_dict["edit"] = edit

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PatchHooksNameSettingsBodyType0.from_dict requires a mapping")
        d = dict(src_dict)
        if "edit" in d:
            raise ValueError("PatchHooksNameSettingsBodyType0 cannot include 'edit'")
        settings = PatchHooksNameSettingsBodyType0Settings.from_dict(d.pop("settings"))

        _edit = d.pop("edit", UNSET)
        edit: PatchHooksNameSettingsBodyType0Edit | Unset
        if isinstance(_edit, Unset):
            edit = UNSET
        else:
            edit = PatchHooksNameSettingsBodyType0Edit.from_dict(_edit)

        if cls is PatchHooksNameSettingsBodyType0:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            patch_hooks_name_settings_body_type_0 = cls(
                settings,
                edit,
            )
        else:
            patch_hooks_name_settings_body_type_0 = cls(
                settings=settings,
                edit=edit,
            )

        if d or cls is not PatchHooksNameSettingsBodyType0:
            patch_hooks_name_settings_body_type_0.additional_properties = d
        return patch_hooks_name_settings_body_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        if key in ["edit"]:
            raise ValueError("PatchHooksNameSettingsBodyType0 cannot include " + repr(key))
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.patch_hooks_name_settings_body_type_0_edit import PatchHooksNameSettingsBodyType0Edit
from ..models.patch_hooks_name_settings_body_type_0_settings import PatchHooksNameSettingsBodyType0Settings
