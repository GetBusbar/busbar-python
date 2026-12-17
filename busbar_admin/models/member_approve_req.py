from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="MemberApproveReq")


@_attrs_define(repr=False)
class MemberApproveReq:
    """`POST /{term}/{name}/approve`: the item fingerprint the operator reviewed.

    Attributes:
        fingerprint (str): The fingerprint the member's sighting reported: 64 lowercase hex digits.
    """

    fingerprint: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fingerprint = self.fingerprint

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["fingerprint"] = fingerprint

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MemberApproveReq.from_dict requires a mapping")
        d = dict(src_dict)
        fingerprint = d.pop("fingerprint")
        if not isinstance(fingerprint, str):
            raise TypeError("Expected a string for fingerprint")

        member_approve_req = cls(
            fingerprint=fingerprint,
        )

        if d or cls is not MemberApproveReq:
            member_approve_req.additional_properties = d
        return member_approve_req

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
