from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KeyCredentialView")


@_attrs_define(repr=False)
class KeyCredentialView:
    """One entry of `KeyView.credentials`.

    Attributes:
        created_at (int): Unix seconds.
        kind (str):
        public_id (str):
        slot (int):
    """

    created_at: int

    kind: str

    public_id: str

    slot: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        kind = self.kind

        public_id = self.public_id

        slot = self.slot

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["created_at"] = created_at
        field_dict["kind"] = kind
        field_dict["public_id"] = public_id
        field_dict["slot"] = slot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyCredentialView.from_dict requires a mapping")
        d = dict(src_dict)
        created_at = d.pop("created_at")
        if not isinstance(created_at, int) or isinstance(created_at, bool):
            raise TypeError("Expected an integer for created_at")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        public_id = d.pop("public_id")
        if not isinstance(public_id, str):
            raise TypeError("Expected a string for public_id")

        slot = d.pop("slot")
        if not isinstance(slot, int) or isinstance(slot, bool):
            raise TypeError("Expected an integer for slot")

        if cls is KeyCredentialView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_credential_view = cls(
                created_at,
                kind,
                public_id,
                slot,
            )
        else:
            key_credential_view = cls(
                created_at=created_at,
                kind=kind,
                public_id=public_id,
                slot=slot,
            )

        if d or cls is not KeyCredentialView:
            key_credential_view.additional_properties = d
        return key_credential_view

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
