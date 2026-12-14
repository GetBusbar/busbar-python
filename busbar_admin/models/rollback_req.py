from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RollbackReq")


@_attrs_define(repr=False)
class RollbackReq:
    """The `POST /api/v1/admin/config/rollback` request body. Optimistic concurrency rides `If-Match`.

    Attributes:
        version (int): The retained version to restore.
    """

    version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RollbackReq.from_dict requires a mapping")
        d = dict(src_dict)
        version = d.pop("version")
        if not isinstance(version, int) or isinstance(version, bool):
            raise TypeError("Expected an integer for version")

        rollback_req = cls(
            version=version,
        )

        if d or cls is not RollbackReq:
            rollback_req.additional_properties = d
        return rollback_req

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
