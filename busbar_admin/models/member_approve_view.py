from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="MemberApproveView")


@_attrs_define(repr=False)
class MemberApproveView:
    """`POST /{term}/{name}/approve`'s answer: the member's item, approved.

    Attributes:
        fingerprint (str): The fingerprint the item is approved at.
        key (str): The item's trust key, `<instance>/<member>/<item>`, as `GET /trust` lists it.
        member (str): The member, as its registration names it.
        state (str): `approved`.
    """

    fingerprint: str

    key: str

    member: str

    state: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fingerprint = self.fingerprint

        key = self.key

        member = self.member

        state = self.state

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["fingerprint"] = fingerprint
        field_dict["key"] = key
        field_dict["member"] = member
        field_dict["state"] = state

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MemberApproveView.from_dict requires a mapping")
        d = dict(src_dict)
        fingerprint = d.pop("fingerprint")
        if not isinstance(fingerprint, str):
            raise TypeError("Expected a string for fingerprint")

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        member = d.pop("member")
        if not isinstance(member, str):
            raise TypeError("Expected a string for member")

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        if cls is MemberApproveView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            member_approve_view = cls(
                fingerprint,
                key,
                member,
                state,
            )
        else:
            member_approve_view = cls(
                fingerprint=fingerprint,
                key=key,
                member=member,
                state=state,
            )

        if d or cls is not MemberApproveView:
            member_approve_view.additional_properties = d
        return member_approve_view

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
