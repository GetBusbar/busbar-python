from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LedgerMigrationMarker")


@_attrs_define(repr=False)
class LedgerMigrationMarker:
    """The shape of a migration marker, kept for clients that read it. This node never serves one:
    `marker` is always null.

        Attributes:
            balances (int): How many balances the opening carries.
            body_hash (str): A 32-byte digest as 64 lower-case hex characters.
            cells_read (int): How many of the previous release's cells were read to arrive at them.
            checkpoint_seq (int): The checkpoint the migration sealed.
            node (int): Which node sealed it.
            rate_card_version (int): Which rate-card version the opening entries were priced under.
            sealed_at (int): When, in whole seconds.
    """

    balances: int

    body_hash: str

    cells_read: int

    checkpoint_seq: int

    node: int

    rate_card_version: int

    sealed_at: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        balances = self.balances

        body_hash = self.body_hash

        cells_read = self.cells_read

        checkpoint_seq = self.checkpoint_seq

        node = self.node

        rate_card_version = self.rate_card_version

        sealed_at = self.sealed_at

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["balances"] = balances
        field_dict["body_hash"] = body_hash
        field_dict["cells_read"] = cells_read
        field_dict["checkpoint_seq"] = checkpoint_seq
        field_dict["node"] = node
        field_dict["rate_card_version"] = rate_card_version
        field_dict["sealed_at"] = sealed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerMigrationMarker.from_dict requires a mapping")
        d = dict(src_dict)
        balances = d.pop("balances")

        body_hash = d.pop("body_hash")

        cells_read = d.pop("cells_read")

        checkpoint_seq = d.pop("checkpoint_seq")

        node = d.pop("node")

        rate_card_version = d.pop("rate_card_version")

        sealed_at = d.pop("sealed_at")

        if cls is LedgerMigrationMarker:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_migration_marker = cls(
                balances,
                body_hash,
                cells_read,
                checkpoint_seq,
                node,
                rate_card_version,
                sealed_at,
            )
        else:
            ledger_migration_marker = cls(
                balances=balances,
                body_hash=body_hash,
                cells_read=cells_read,
                checkpoint_seq=checkpoint_seq,
                node=node,
                rate_card_version=rate_card_version,
                sealed_at=sealed_at,
            )

        if d or cls is not LedgerMigrationMarker:
            ledger_migration_marker.additional_properties = d
        return ledger_migration_marker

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
