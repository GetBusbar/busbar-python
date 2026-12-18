from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AuditChainSignedHead")


def _parse_key_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for key_id")
    return cast("None | str", data)


def _parse_signature(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for signature")
    return cast("None | str", data)


@_attrs_define(repr=False)
class AuditChainSignedHead:
    """One signed head of the audit record chain.

    Attributes:
        hash_ (str): The chain digest at that position.
        key_id (None | str): Which key signed it, or null for an unsigned chain.
        seq (int): The chain position this head seals.
        signature (None | str): The head's signature, or null for an unsigned chain.
        wall (int): When the head was sealed, in whole seconds.
    """

    hash_: str

    key_id: None | str

    seq: int

    signature: None | str

    wall: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")
        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        key_id: None | str
        key_id = self.key_id

        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")
        seq = self.seq

        signature: None | str
        signature = self.signature

        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")
        wall = self.wall

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["hash"] = hash_
        field_dict["key_id"] = key_id
        field_dict["seq"] = seq
        field_dict["signature"] = signature
        field_dict["wall"] = wall

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainSignedHead.from_dict requires a mapping")
        d = dict(src_dict)
        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")

        key_id = _parse_key_id(d.pop("key_id"))

        seq = d.pop("seq")
        if not isinstance(seq, int) or isinstance(seq, bool):
            raise TypeError("Expected an integer for seq")
        if seq < 0:
            raise ValueError("seq must be >= 0")
        if seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")

        signature = _parse_signature(d.pop("signature"))

        wall = d.pop("wall")
        if not isinstance(wall, int) or isinstance(wall, bool):
            raise TypeError("Expected an integer for wall")
        if wall < 0:
            raise ValueError("wall must be >= 0")
        if wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

        if cls is AuditChainSignedHead:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_signed_head = cls(
                hash_,
                key_id,
                seq,
                signature,
                wall,
            )
        else:
            audit_chain_signed_head = cls(
                hash_=hash_,
                key_id=key_id,
                seq=seq,
                signature=signature,
                wall=wall,
            )

        if d or cls is not AuditChainSignedHead:
            audit_chain_signed_head.additional_properties = d
        return audit_chain_signed_head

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
