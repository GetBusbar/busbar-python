from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigReloadView")


def _parse_note(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for note")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class ConfigReloadView:
    """`POST /config/reload`: reload-from-disk result.

    Attributes:
        config_version (int):
        reloaded (bool):
        note (None | str | Unset): A human note naming the plane sections awaiting restart (omitted with them).
        reload_to_apply (list[str] | Unset): The plane sections this configuration writes whose plane the process did
            not open at boot:
            a plane is opened once, at process start, when its section is configured, so each is stored
            and validated but serves nothing until the next RESTART. Omitted when none.
    """

    config_version: int

    reloaded: bool

    note: None | str | Unset = UNSET

    reload_to_apply: list[str] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        config_version = self.config_version

        reloaded = self.reloaded

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        reload_to_apply: list[str] | Unset = UNSET
        if not isinstance(self.reload_to_apply, Unset):
            reload_to_apply = self.reload_to_apply

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config_version"] = config_version
        field_dict["reloaded"] = reloaded
        if not isinstance(note, Unset):
            field_dict["note"] = note
        if not isinstance(reload_to_apply, Unset):
            field_dict["reload_to_apply"] = reload_to_apply

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigReloadView.from_dict requires a mapping")
        d = dict(src_dict)
        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        reloaded = d.pop("reloaded")
        if not isinstance(reloaded, bool):
            raise TypeError("Expected a boolean for reloaded")

        note = _parse_note(d.pop("note", UNSET))

        _reload_to_apply = d.pop("reload_to_apply", UNSET)
        reload_to_apply: list[str] | Unset = UNSET
        if _reload_to_apply is not UNSET:
            if not isinstance(_reload_to_apply, list):
                raise TypeError("Expected a list for reload_to_apply")
            if not all(isinstance(item, str) for item in _reload_to_apply):
                raise TypeError("Invalid list element for reload_to_apply")
            reload_to_apply = cast("list[str]", _reload_to_apply)

        if cls is ConfigReloadView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_reload_view = cls(
                config_version,
                reloaded,
                note,
                reload_to_apply,
            )
        else:
            config_reload_view = cls(
                config_version=config_version,
                reloaded=reloaded,
                note=note,
                reload_to_apply=reload_to_apply,
            )

        if d or cls is not ConfigReloadView:
            config_reload_view.additional_properties = d
        return config_reload_view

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
