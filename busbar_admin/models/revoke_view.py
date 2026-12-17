from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="RevokeView")


@_attrs_define(repr=False)
class RevokeView:
    """`POST /keys/{id}/revoke`: the revoked key's id (denylisted without deleting the binding). 1.5.0.

    Attributes:
        revoked (str): The id that was revoked (durably denylisted; the binding record remains).
    """

    revoked: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        revoked = self.revoked

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["revoked"] = revoked

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RevokeView.from_dict requires a mapping")
        d = dict(src_dict)
        revoked = d.pop("revoked")
        if not isinstance(revoked, str):
            raise TypeError("Expected a string for revoked")

        revoke_view = cls(
            revoked=revoked,
        )

        if d or cls is not RevokeView:
            revoke_view.additional_properties = d
        return revoke_view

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
