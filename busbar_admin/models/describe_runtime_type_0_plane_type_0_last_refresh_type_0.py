from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0LastRefreshType0")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0LastRefreshType0:
    """Its last provider-catalog refresh report; null before one"""

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = dict(self.additional_properties)

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0LastRefreshType0.from_dict requires a mapping")
        d = dict(src_dict)
        describe_runtime_type_0_plane_type_0_last_refresh_type_0 = cls()

        describe_runtime_type_0_plane_type_0_last_refresh_type_0.additional_properties = d
        return describe_runtime_type_0_plane_type_0_last_refresh_type_0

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
