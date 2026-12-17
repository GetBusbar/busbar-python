from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="RateHistoryMigration")


@_attrs_define(repr=False)
class RateHistoryMigration:
    """Where a migrated entry came from.

    Attributes:
        node (str): The journal node, 16 lowercase hexadecimal digits.
        node_seq (str): Its position on that node's chain, as decimal text.
        opening (bool): Whether it was that chain's opening entry.
    """

    node: str

    node_seq: str

    opening: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node = self.node

        node_seq = self.node_seq

        opening = self.opening

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["node"] = node
        field_dict["node_seq"] = node_seq
        field_dict["opening"] = opening

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryMigration.from_dict requires a mapping")
        d = dict(src_dict)
        node = d.pop("node")
        if not isinstance(node, str):
            raise TypeError("Expected a string for node")

        node_seq = d.pop("node_seq")
        if not isinstance(node_seq, str):
            raise TypeError("Expected a string for node_seq")

        opening = d.pop("opening")
        if not isinstance(opening, bool):
            raise TypeError("Expected a boolean for opening")

        if cls is RateHistoryMigration:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_migration = cls(
                node,
                node_seq,
                opening,
            )
        else:
            rate_history_migration = cls(
                node=node,
                node_seq=node_seq,
                opening=opening,
            )

        if d or cls is not RateHistoryMigration:
            rate_history_migration.additional_properties = d
        return rate_history_migration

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
