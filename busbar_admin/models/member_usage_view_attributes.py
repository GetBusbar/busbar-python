from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="MemberUsageViewAttributes")


@_attrs_define(repr=False)
class MemberUsageViewAttributes:
    """The facts the row's plane declared its records carry that are constant over the row (its
    `/kinds` row's `record_attributes` with `source: served`: the member that served the
    units), each under the plane's name: core names none of them. A per-unit fact (`source:
    named`) has no one value over the units a row sums and stays on `/records` (D394). Empty
    for a plane that declares none.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = dict(self.additional_properties)

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MemberUsageViewAttributes.from_dict requires a mapping")
        d = dict(src_dict)
        member_usage_view_attributes = cls()

        for prop in d.values():
            if not isinstance(prop, str):
                raise TypeError("Expected a string for additional property")
        member_usage_view_attributes.additional_properties = d
        return member_usage_view_attributes

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
