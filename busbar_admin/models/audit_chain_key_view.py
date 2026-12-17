from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AuditChainKeyView")


@_attrs_define(repr=False)
class AuditChainKeyView:
    """One published verifying key. Public halves only.

    Attributes:
        algorithm (str):
        key_id (str):
        public_key (str): The verifying key, as hex.
    """

    algorithm: str

    key_id: str

    public_key: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        key_id = self.key_id

        public_key = self.public_key

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["algorithm"] = algorithm
        field_dict["key_id"] = key_id
        field_dict["public_key"] = public_key

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainKeyView.from_dict requires a mapping")
        d = dict(src_dict)
        algorithm = d.pop("algorithm")
        if not isinstance(algorithm, str):
            raise TypeError("Expected a string for algorithm")

        key_id = d.pop("key_id")
        if not isinstance(key_id, str):
            raise TypeError("Expected a string for key_id")

        public_key = d.pop("public_key")
        if not isinstance(public_key, str):
            raise TypeError("Expected a string for public_key")

        if cls is AuditChainKeyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_key_view = cls(
                algorithm,
                key_id,
                public_key,
            )
        else:
            audit_chain_key_view = cls(
                algorithm=algorithm,
                key_id=key_id,
                public_key=public_key,
            )

        if d or cls is not AuditChainKeyView:
            audit_chain_key_view.additional_properties = d
        return audit_chain_key_view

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
