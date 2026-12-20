from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="PluginRollbackReq")


def _validate_expected_archive_sha256(value: Any) -> None:
    if isinstance(value, Unset):
        return
    if not isinstance(value, str):
        raise TypeError("Expected a string for expected_archive_sha256")
    if re.fullmatch("^[0-9a-f]{64}$", value) is None:
        raise ValueError("Invalid value for expected_archive_sha256")


@_attrs_define(repr=False)
class PluginRollbackReq:
    """The `POST /api/v1/admin/plugins/rollback` body: the target library FILENAME to roll DOWN to.

    Attributes:
        file (str): The plugin tarball FILENAME (in the plugins directory) carrying the prior version to pin to.
        expected_archive_sha256 (str | Unset): Optional exact SHA-256 of the complete archive reviewed by the caller.
            Stale/missing = 409.
    """

    file: str

    expected_archive_sha256: str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_expected_archive_sha256(self.expected_archive_sha256)

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        expected_archive_sha256 = self.expected_archive_sha256

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["file"] = file
        if not isinstance(expected_archive_sha256, Unset):
            field_dict["expected_archive_sha256"] = expected_archive_sha256
        _validate_expected_archive_sha256(field_dict.get("expected_archive_sha256", UNSET))

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginRollbackReq.from_dict requires a mapping")
        d = dict(src_dict)
        file = d.pop("file")
        if not isinstance(file, str):
            raise TypeError("Expected a string for file")

        expected_archive_sha256 = d.pop("expected_archive_sha256", UNSET)
        if not isinstance(expected_archive_sha256, Unset) and (not isinstance(expected_archive_sha256, str)):
            raise TypeError("Expected a string for expected_archive_sha256")

        if cls is PluginRollbackReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_rollback_req = cls(
                file,
                expected_archive_sha256,
            )
        else:
            plugin_rollback_req = cls(
                file=file,
                expected_archive_sha256=expected_archive_sha256,
            )

        if d or cls is not PluginRollbackReq:
            plugin_rollback_req.additional_properties = d
        return plugin_rollback_req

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
