from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="HookReportedStatus")


def _parse_settings_keys(data: object) -> list[str] | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    if isinstance(data, list):
        _settings_keys_type_0 = data
        if not isinstance(_settings_keys_type_0, list):
            raise TypeError("Expected a list for settings_keys_type_0")
        if not all(isinstance(item, str) for item in _settings_keys_type_0):
            raise TypeError("Invalid list element for settings_keys_type_0")
        settings_keys_type_0 = cast("list[str]", _settings_keys_type_0)

        return settings_keys_type_0
    if _last_err is not None:
        raise ValueError("Invalid value for settings_keys") from _last_err
    raise ValueError("Invalid value for settings_keys")


def _parse_settings_version(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for settings_version")
    return cast("int | None", data)


@_attrs_define(repr=False)
class HookReportedStatus:
    """The reported settings shape is retained in the schema. Native hooks do not echo running
    settings, so this response field is null.

        Attributes:
            settings_keys (list[str] | None): Sorted KEY NAMES of the observed settings bag, never its values.
            settings_version (int | None):
    """

    settings_keys: list[str] | None

    settings_version: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.settings_version is not None:
            if not isinstance(self.settings_version, int) or isinstance(self.settings_version, bool):
                raise TypeError("Expected an integer for settings_version")
            if self.settings_version < 0:
                raise ValueError("settings_version must be >= 0")
            if self.settings_version > 18446744073709551615:
                raise ValueError("settings_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        settings_keys: list[str] | None
        settings_keys = self.settings_keys

        if self.settings_version is not None:
            if not isinstance(self.settings_version, int) or isinstance(self.settings_version, bool):
                raise TypeError("Expected an integer for settings_version")
            if self.settings_version < 0:
                raise ValueError("settings_version must be >= 0")
            if self.settings_version > 18446744073709551615:
                raise ValueError("settings_version must be <= 18446744073709551615")
        settings_version: int | None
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
            raise TypeError("HookReportedStatus.from_dict requires a mapping")
        d = dict(src_dict)

        settings_keys = _parse_settings_keys(d.pop("settings_keys"))

        settings_version = _parse_settings_version(d.pop("settings_version"))

        if settings_version is not None:
            if not isinstance(settings_version, int) or isinstance(settings_version, bool):
                raise TypeError("Expected an integer for settings_version")
            if settings_version < 0:
                raise ValueError("settings_version must be >= 0")
            if settings_version > 18446744073709551615:
                raise ValueError("settings_version must be <= 18446744073709551615")

        if cls is HookReportedStatus:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_reported_status = cls(
                settings_keys,
                settings_version,
            )
        else:
            hook_reported_status = cls(
                settings_keys=settings_keys,
                settings_version=settings_version,
            )

        if d or cls is not HookReportedStatus:
            hook_reported_status.additional_properties = d
        return hook_reported_status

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
