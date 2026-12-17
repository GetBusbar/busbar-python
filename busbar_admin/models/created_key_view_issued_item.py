from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CreatedKeyViewIssuedItem")


@_attrs_define(repr=False)
class CreatedKeyViewIssuedItem:
    """
    Attributes:
        kind (str): The issued kind (the declaring auth plugin's D_ISSUED_KIND).
        public_id (str): The credential's public id. Not secret.
        secret (str): The credential's secret, shown exactly once.
    """

    kind: str

    public_id: str

    secret: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        public_id = self.public_id

        secret = self.secret

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["kind"] = kind
        field_dict["public_id"] = public_id
        field_dict["secret"] = secret

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CreatedKeyViewIssuedItem.from_dict requires a mapping")
        d = dict(src_dict)
        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        public_id = d.pop("public_id")
        if not isinstance(public_id, str):
            raise TypeError("Expected a string for public_id")

        secret = d.pop("secret")
        if not isinstance(secret, str):
            raise TypeError("Expected a string for secret")

        if cls is CreatedKeyViewIssuedItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            created_key_view_issued_item = cls(
                kind,
                public_id,
                secret,
            )
        else:
            created_key_view_issued_item = cls(
                kind=kind,
                public_id=public_id,
                secret=secret,
            )

        if d or cls is not CreatedKeyViewIssuedItem:
            created_key_view_issued_item.additional_properties = d
        return created_key_view_issued_item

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
