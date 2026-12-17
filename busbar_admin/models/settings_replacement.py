from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.settings_replacement_edit import SettingsReplacementEdit
    from ..models.settings_replacement_settings import SettingsReplacementSettings


T = TypeVar("T", bound="SettingsReplacement")


@_attrs_define(repr=False)
class SettingsReplacement:
    """
    Attributes:
        settings (SettingsReplacementSettings):
        edit (SettingsReplacementEdit | Unset):
    """

    settings: SettingsReplacementSettings

    edit: SettingsReplacementEdit | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        settings = self.settings.to_dict()

        edit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.edit, Unset):
            edit = self.edit.to_dict()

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
            raise TypeError("SettingsReplacement.from_dict requires a mapping")
        d = dict(src_dict)
        settings = SettingsReplacementSettings.from_dict(d.pop("settings"))

        _edit = d.pop("edit", UNSET)
        edit: SettingsReplacementEdit | Unset
        if isinstance(_edit, Unset):
            edit = UNSET
        else:
            edit = SettingsReplacementEdit.from_dict(_edit)

        if cls is SettingsReplacement:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            settings_replacement = cls(
                settings,
                edit,
            )
        else:
            settings_replacement = cls(
                settings=settings,
                edit=edit,
            )

        if d or cls is not SettingsReplacement:
            settings_replacement.additional_properties = d
        return settings_replacement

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.settings_replacement_edit import SettingsReplacementEdit
from ..models.settings_replacement_settings import SettingsReplacementSettings
