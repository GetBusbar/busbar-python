from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LedgerChainHead")


@_attrs_define(repr=False)
class LedgerChainHead:
    """One node's journal head, as a checkpoint would carry it. This node never serves one: no checkpoint
    is sealed.

        Attributes:
            hash_ (str): A 32-byte digest as 64 lower-case hex characters.
            node (int):
            node_seq (int):
    """

    hash_: str

    node: int

    node_seq: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        if not isinstance(self.node_seq, int) or isinstance(self.node_seq, bool):
            raise TypeError("Expected an integer for node_seq")
        if self.node_seq < 0:
            raise ValueError("node_seq must be >= 0")
        if self.node_seq > 18446744073709551615:
            raise ValueError("node_seq must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        node = self.node

        if not isinstance(self.node_seq, int) or isinstance(self.node_seq, bool):
            raise TypeError("Expected an integer for node_seq")
        if self.node_seq < 0:
            raise ValueError("node_seq must be >= 0")
        if self.node_seq > 18446744073709551615:
            raise ValueError("node_seq must be <= 18446744073709551615")
        node_seq = self.node_seq

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["hash"] = hash_
        field_dict["node"] = node
        field_dict["node_seq"] = node_seq

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerChainHead.from_dict requires a mapping")
        d = dict(src_dict)
        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")
        if re.fullmatch("^[0-9a-f]{64}$", hash_) is None:
            raise ValueError("Invalid value for hash")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if node < 0:
            raise ValueError("node must be >= 0")
        if node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")

        node_seq = d.pop("node_seq")
        if not isinstance(node_seq, int) or isinstance(node_seq, bool):
            raise TypeError("Expected an integer for node_seq")
        if node_seq < 0:
            raise ValueError("node_seq must be >= 0")
        if node_seq > 18446744073709551615:
            raise ValueError("node_seq must be <= 18446744073709551615")

        if cls is LedgerChainHead:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_chain_head = cls(
                hash_,
                node,
                node_seq,
            )
        else:
            ledger_chain_head = cls(
                hash_=hash_,
                node=node,
                node_seq=node_seq,
            )

        if d or cls is not LedgerChainHead:
            ledger_chain_head.additional_properties = d
        return ledger_chain_head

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
