from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExactAdjustReqDelta")


@_attrs_define(repr=False)
class ExactAdjustReqDelta:
    additional_properties: dict[str, Decimal | float | int | str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ExactAdjustReqDelta.from_dict requires a mapping")
        d = dict(src_dict)
        exact_adjust_req_delta = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = cast("Decimal | float | int | str", prop_dict)

            additional_properties[prop_name] = additional_property

        exact_adjust_req_delta.additional_properties = additional_properties
        return exact_adjust_req_delta

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Decimal | float | int | str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Decimal | float | int | str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
