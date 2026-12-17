from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.class_usage import ClassUsage


T = TypeVar("T", bound="MemberUsageViewClasses")


@_attrs_define(repr=False)
class MemberUsageViewClasses:
    """Every ledgered raw class, keyed by the class name the plane declared ([`ClassUsage`]), with
    its count and its cost. Classes are disjoint; a plane's declared parent totals are not
    repeated here. Absent when the row carries none.

    """

    additional_properties: dict[str, ClassUsage] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MemberUsageViewClasses.from_dict requires a mapping")
        d = dict(src_dict)
        member_usage_view_classes = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ClassUsage.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        member_usage_view_classes.additional_properties = additional_properties
        return member_usage_view_classes

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ClassUsage:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ClassUsage) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.class_usage import ClassUsage
