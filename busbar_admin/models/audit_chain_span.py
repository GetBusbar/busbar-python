from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AuditChainSpan")


@_attrs_define(repr=False)
class AuditChainSpan:
    """One chain as a page observed it: what is retained of it and its newest record.

    Attributes:
        chain (str): The chain (see `AuditEntry::chain`).
        head_hash (str): The `hash` of the chain's newest retained record.
        retained_count (str): How many of the chain's records are retained, as a decimal string. Less than
            `retained_to - retained_from + 1` means records are missing inside the retained range.
        retained_from (str): Lowest and highest retained `seq` of the chain, as decimal strings.
        retained_to (str):
    """

    chain: str

    head_hash: str

    retained_count: str

    retained_from: str

    retained_to: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chain = self.chain

        head_hash = self.head_hash

        retained_count = self.retained_count

        retained_from = self.retained_from

        retained_to = self.retained_to

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["chain"] = chain
        field_dict["head_hash"] = head_hash
        field_dict["retained_count"] = retained_count
        field_dict["retained_from"] = retained_from
        field_dict["retained_to"] = retained_to

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainSpan.from_dict requires a mapping")
        d = dict(src_dict)
        chain = d.pop("chain")
        if not isinstance(chain, str):
            raise TypeError("Expected a string for chain")

        head_hash = d.pop("head_hash")
        if not isinstance(head_hash, str):
            raise TypeError("Expected a string for head_hash")

        retained_count = d.pop("retained_count")
        if not isinstance(retained_count, str):
            raise TypeError("Expected a string for retained_count")

        retained_from = d.pop("retained_from")
        if not isinstance(retained_from, str):
            raise TypeError("Expected a string for retained_from")

        retained_to = d.pop("retained_to")
        if not isinstance(retained_to, str):
            raise TypeError("Expected a string for retained_to")

        if cls is AuditChainSpan:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_span = cls(
                chain,
                head_hash,
                retained_count,
                retained_from,
                retained_to,
            )
        else:
            audit_chain_span = cls(
                chain=chain,
                head_hash=head_hash,
                retained_count=retained_count,
                retained_from=retained_from,
                retained_to=retained_to,
            )

        if d or cls is not AuditChainSpan:
            audit_chain_span.additional_properties = d
        return audit_chain_span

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
