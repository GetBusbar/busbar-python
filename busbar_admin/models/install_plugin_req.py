from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="InstallPluginReq")


@_attrs_define(repr=False)
class InstallPluginReq:
    """The `POST /api/v1/admin/plugins` request body: install a SIGNED plugin tarball. The tarball
    bytes ride as base64 (`tarball_b64`): a plugin artifact is opaque binary, so base64 keeps it a
    clean JSON field. The engine RE-VERIFIES the contained signed manifest server-side against the
    running `plugins.*` trust posture (the client is never trusted). `file` is the bare `.tar.gz`
    filename to store it under (storage only; identity comes from the signed manifest inside).

        Attributes:
            file (str):
            tarball_b64 (str):
    """

    file: str

    tarball_b64: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        tarball_b64 = self.tarball_b64

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["file"] = file
        field_dict["tarball_b64"] = tarball_b64

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InstallPluginReq.from_dict requires a mapping")
        d = dict(src_dict)
        file = d.pop("file")
        if not isinstance(file, str):
            raise TypeError("Expected a string for file")

        tarball_b64 = d.pop("tarball_b64")
        if not isinstance(tarball_b64, str):
            raise TypeError("Expected a string for tarball_b64")

        if cls is InstallPluginReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            install_plugin_req = cls(
                file,
                tarball_b64,
            )
        else:
            install_plugin_req = cls(
                file=file,
                tarball_b64=tarball_b64,
            )

        if d or cls is not InstallPluginReq:
            install_plugin_req.additional_properties = d
        return install_plugin_req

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
