from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="HookDesiredStatus")


@_attrs_define(repr=False)
class HookDesiredStatus:
    """The DESIRED settings side of `hooks/{name}/status`: busbar's registry copy of the hook's settings
    (KEY NAMES only, see [`super::HookView::settings_keys`]) and their version.

        Attributes:
            settings_keys (list[str]): Sorted KEY NAMES of the desired settings bag, never its values.
            settings_version (int):
    """

    settings_keys: list[str]

    settings_version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.settings_version, int) or isinstance(self.settings_version, bool):
            raise TypeError("Expected an integer for settings_version")
        if self.settings_version < 0:
            raise ValueError("settings_version must be >= 0")
        if self.settings_version > 18446744073709551615:
            raise ValueError("settings_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        settings_keys = self.settings_keys

        if not isinstance(self.settings_version, int) or isinstance(self.settings_version, bool):
            raise TypeError("Expected an integer for settings_version")
        if self.settings_version < 0:
            raise ValueError("settings_version must be >= 0")
        if self.settings_version > 18446744073709551615:
            raise ValueError("settings_version must be <= 18446744073709551615")
        settings_version = self.settings_version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["settings_keys"] = settings_keys
        field_dict["settings_version"] = settings_version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookDesiredStatus.from_dict requires a mapping")
        d = dict(src_dict)
        _settings_keys = d.pop("settings_keys")
        if not isinstance(_settings_keys, list):
            raise TypeError("Expected a list for settings_keys")
        if not all(isinstance(item, str) for item in _settings_keys):
            raise TypeError("Invalid list element for settings_keys")
        settings_keys = cast("list[str]", _settings_keys)

        settings_version = d.pop("settings_version")
        if not isinstance(settings_version, int) or isinstance(settings_version, bool):
            raise TypeError("Expected an integer for settings_version")
        if settings_version < 0:
            raise ValueError("settings_version must be >= 0")
        if settings_version > 18446744073709551615:
            raise ValueError("settings_version must be <= 18446744073709551615")

        if cls is HookDesiredStatus:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_desired_status = cls(
                settings_keys,
                settings_version,
            )
        else:
            hook_desired_status = cls(
                settings_keys=settings_keys,
                settings_version=settings_version,
            )

        if d or cls is not HookDesiredStatus:
            hook_desired_status.additional_properties = d
        return hook_desired_status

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
