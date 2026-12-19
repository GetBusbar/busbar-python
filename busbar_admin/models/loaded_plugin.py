from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="LoadedPlugin")


def _parse_archive_sha256(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for archive_sha256")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class LoadedPlugin:
    """One `BuildInfo.plugins_loaded` entry: a plugin the plugins directory admitted.

    Attributes:
        file (str): The archive's file name in the plugins directory.
        kind (str): Its kind word.
        name (str): The plugin's canonical name.
        version (str): Its version, as its manifest states it.
        archive_sha256 (None | str | Unset): Lowercase hex SHA-256 of the exact admitted archive. Absent when the loader
            kept none.
    """

    file: str

    kind: str

    name: str

    version: str

    archive_sha256: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        kind = self.kind

        name = self.name

        version = self.version

        archive_sha256: None | str | Unset
        if isinstance(self.archive_sha256, Unset):
            archive_sha256 = UNSET
        else:
            archive_sha256 = self.archive_sha256

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["file"] = file
        field_dict["kind"] = kind
        field_dict["name"] = name
        field_dict["version"] = version
        if not isinstance(archive_sha256, Unset):
            field_dict["archive_sha256"] = archive_sha256

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LoadedPlugin.from_dict requires a mapping")
        d = dict(src_dict)
        file = d.pop("file")
        if not isinstance(file, str):
            raise TypeError("Expected a string for file")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        version = d.pop("version")
        if not isinstance(version, str):
            raise TypeError("Expected a string for version")

        archive_sha256 = _parse_archive_sha256(d.pop("archive_sha256", UNSET))

        if isinstance(archive_sha256, str) and re.fullmatch("^[0-9a-f]{64}$", archive_sha256) is None:
            raise ValueError("Invalid value for archive_sha256")

        if cls is LoadedPlugin:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            loaded_plugin = cls(
                file,
                kind,
                name,
                version,
                archive_sha256,
            )
        else:
            loaded_plugin = cls(
                file=file,
                kind=kind,
                name=name,
                version=version,
                archive_sha256=archive_sha256,
            )

        if d or cls is not LoadedPlugin:
            loaded_plugin.additional_properties = d
        return loaded_plugin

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
