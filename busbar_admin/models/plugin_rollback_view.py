from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="PluginRollbackView")


@_attrs_define(repr=False)
class PluginRollbackView:
    """The result of an EXPLICIT plugin ROLLBACK (`POST /api/v1/admin/plugins/rollback`, 1.5.0
    rollback-friendly versioning): the operator deliberately pinned a plugin DOWN to a prior version and
    the engine hot-swapped to that artifact. The pin is persisted (survives restart) and the trust
    floor was lowered to EXACTLY the pinned version for THIS plugin; a lower artifact still cannot
    load, and an automatic/silent replay of an old artifact is still refused (only this explicit,
    audited action lowered the floor). Additive-only; never a secret.

        Attributes:
            config_version (int): The now-live config version after the hot swap (the ETag the response also carries).
            file (str): The library FILENAME the rollback selected in the plugins directory.
            name (str): The plugin's canonical manifest name that was pinned.
            note (str): A human note on the rollback's semantics + durability.
            publisher (str): The manifest publisher of the pinned artifact (`busbar` = first-party).
            version (str): The version the plugin was pinned DOWN to (now serving), from the target artifact's manifest.
    """

    config_version: int

    file: str

    name: str

    note: str

    publisher: str

    version: str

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

        file = self.file

        name = self.name

        note = self.note

        publisher = self.publisher

        version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config_version"] = config_version
        field_dict["file"] = file
        field_dict["name"] = name
        field_dict["note"] = note
        field_dict["publisher"] = publisher
        field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginRollbackView.from_dict requires a mapping")
        d = dict(src_dict)
        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        file = d.pop("file")
        if not isinstance(file, str):
            raise TypeError("Expected a string for file")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        note = d.pop("note")
        if not isinstance(note, str):
            raise TypeError("Expected a string for note")

        publisher = d.pop("publisher")
        if not isinstance(publisher, str):
            raise TypeError("Expected a string for publisher")

        version = d.pop("version")
        if not isinstance(version, str):
            raise TypeError("Expected a string for version")

        if cls is PluginRollbackView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_rollback_view = cls(
                config_version,
                file,
                name,
                note,
                publisher,
                version,
            )
        else:
            plugin_rollback_view = cls(
                config_version=config_version,
                file=file,
                name=name,
                note=note,
                publisher=publisher,
                version=version,
            )

        if d or cls is not PluginRollbackView:
            plugin_rollback_view.additional_properties = d
        return plugin_rollback_view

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
