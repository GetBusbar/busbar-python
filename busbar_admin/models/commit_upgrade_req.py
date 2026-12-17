from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CommitUpgradeReq")


@_attrs_define(repr=False)
class CommitUpgradeReq:
    """`POST /commit-upgrade`: the release the fleet commits to.

    Attributes:
        version (str): The release this node runs. Any other is refused.
    """

    version: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CommitUpgradeReq.from_dict requires a mapping")
        d = dict(src_dict)
        version = d.pop("version")
        if not isinstance(version, str):
            raise TypeError("Expected a string for version")

        commit_upgrade_req = cls(
            version=version,
        )

        if d or cls is not CommitUpgradeReq:
            commit_upgrade_req.additional_properties = d
        return commit_upgrade_req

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
