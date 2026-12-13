from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HookReportedStatus")


def _parse_settings_keys(data: object) -> list[str] | None:
    if data is None:
        return data
    try:
        if isinstance(data, list):
            settings_keys_type_0 = cast("list[str]", data)

            return settings_keys_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    raise ValueError("Invalid value for settings_keys")


@_attrs_define(repr=False)
class HookReportedStatus:
    """The REPORTED settings side of `hooks/{name}/status`: what the hook says it is actually running
    (present only when the hook answered `status`).

    KEY NAMES only, and for a sharper reason than the desired side: the reported bag is the hook's
    ECHO of the SECRET-RESOLVED settings busbar pushed it, i.e. the PLAINTEXT of every `SecretRef`,
    and this read is reachable at READ-ONLY admin scope. `null` when the hook answered `status` but
    reported no settings.

        Attributes:
            settings_keys (list[str] | None): Sorted KEY NAMES of the observed settings bag, never its values.
            settings_version (int | None):
    """

    settings_keys: list[str] | None

    settings_version: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        settings_keys: list[str] | None
        settings_keys = self.settings_keys

        settings_version: int | None
        settings_version = self.settings_version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["settings_keys"] = settings_keys
        field_dict["settings_version"] = settings_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookReportedStatus.from_dict requires a mapping")
        d = dict(src_dict)

        settings_keys = _parse_settings_keys(d.pop("settings_keys"))

        settings_version = cast("int | None", d.pop("settings_version"))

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
