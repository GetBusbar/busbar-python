from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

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

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.balances, int) or isinstance(self.balances, bool):
            raise TypeError("Expected an integer for balances")
        if self.balances < 0:
            raise ValueError("balances must be >= 0")
        if self.balances > 18446744073709551615:
            raise ValueError("balances must be <= 18446744073709551615")
        if not isinstance(self.cells_read, int) or isinstance(self.cells_read, bool):
            raise TypeError("Expected an integer for cells_read")
        if self.cells_read < 0:
            raise ValueError("cells_read must be >= 0")
        if self.cells_read > 18446744073709551615:
            raise ValueError("cells_read must be <= 18446744073709551615")
        if not isinstance(self.checkpoint_seq, int) or isinstance(self.checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if self.checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if self.checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")
        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        if not isinstance(self.rate_card_version, int) or isinstance(self.rate_card_version, bool):
            raise TypeError("Expected an integer for rate_card_version")
        if self.rate_card_version < 0:
            raise ValueError("rate_card_version must be >= 0")
        if self.rate_card_version > 18446744073709551615:
            raise ValueError("rate_card_version must be <= 18446744073709551615")
        if not isinstance(self.sealed_at, int) or isinstance(self.sealed_at, bool):
            raise TypeError("Expected an integer for sealed_at")
        if self.sealed_at < 0:
            raise ValueError("sealed_at must be >= 0")
        if self.sealed_at > 18446744073709551615:
            raise ValueError("sealed_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.balances, int) or isinstance(self.balances, bool):
            raise TypeError("Expected an integer for balances")
        if self.balances < 0:
            raise ValueError("balances must be >= 0")
        if self.balances > 18446744073709551615:
            raise ValueError("balances must be <= 18446744073709551615")
        balances = self.balances

        body_hash = self.body_hash

        if not isinstance(self.cells_read, int) or isinstance(self.cells_read, bool):
            raise TypeError("Expected an integer for cells_read")
        if self.cells_read < 0:
            raise ValueError("cells_read must be >= 0")
        if self.cells_read > 18446744073709551615:
            raise ValueError("cells_read must be <= 18446744073709551615")
        cells_read = self.cells_read

        if not isinstance(self.checkpoint_seq, int) or isinstance(self.checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if self.checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if self.checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")
        checkpoint_seq = self.checkpoint_seq

        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        node = self.node

        if not isinstance(self.rate_card_version, int) or isinstance(self.rate_card_version, bool):
            raise TypeError("Expected an integer for rate_card_version")
        if self.rate_card_version < 0:
            raise ValueError("rate_card_version must be >= 0")
        if self.rate_card_version > 18446744073709551615:
            raise ValueError("rate_card_version must be <= 18446744073709551615")
        rate_card_version = self.rate_card_version

        if not isinstance(self.sealed_at, int) or isinstance(self.sealed_at, bool):
            raise TypeError("Expected an integer for sealed_at")
        if self.sealed_at < 0:
            raise ValueError("sealed_at must be >= 0")
        if self.sealed_at > 18446744073709551615:
            raise ValueError("sealed_at must be <= 18446744073709551615")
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

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerMigrationMarker.from_dict requires a mapping")
        d = dict(src_dict)
        balances = d.pop("balances")
        if not isinstance(balances, int) or isinstance(balances, bool):
            raise TypeError("Expected an integer for balances")
        if balances < 0:
            raise ValueError("balances must be >= 0")
        if balances > 18446744073709551615:
            raise ValueError("balances must be <= 18446744073709551615")

        body_hash = d.pop("body_hash")
        if not isinstance(body_hash, str):
            raise TypeError("Expected a string for body_hash")
        if re.fullmatch("^[0-9a-f]{64}$", body_hash) is None:
            raise ValueError("Invalid value for body_hash")

        cells_read = d.pop("cells_read")
        if not isinstance(cells_read, int) or isinstance(cells_read, bool):
            raise TypeError("Expected an integer for cells_read")
        if cells_read < 0:
            raise ValueError("cells_read must be >= 0")
        if cells_read > 18446744073709551615:
            raise ValueError("cells_read must be <= 18446744073709551615")

        checkpoint_seq = d.pop("checkpoint_seq")
        if not isinstance(checkpoint_seq, int) or isinstance(checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if node < 0:
            raise ValueError("node must be >= 0")
        if node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")

        rate_card_version = d.pop("rate_card_version")
        if not isinstance(rate_card_version, int) or isinstance(rate_card_version, bool):
            raise TypeError("Expected an integer for rate_card_version")
        if rate_card_version < 0:
            raise ValueError("rate_card_version must be >= 0")
        if rate_card_version > 18446744073709551615:
            raise ValueError("rate_card_version must be <= 18446744073709551615")

        sealed_at = d.pop("sealed_at")
        if not isinstance(sealed_at, int) or isinstance(sealed_at, bool):
            raise TypeError("Expected an integer for sealed_at")
        if sealed_at < 0:
            raise ValueError("sealed_at must be >= 0")
        if sealed_at > 18446744073709551615:
            raise ValueError("sealed_at must be <= 18446744073709551615")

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
