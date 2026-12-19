from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.ledger_chain_head import LedgerChainHead
    from ..models.ledger_totals_cell import LedgerTotalsCell


T = TypeVar("T", bound="LedgerCheckpoint")


@_attrs_define(repr=False)
class LedgerCheckpoint:
    """The shape of one sealed checkpoint, kept for clients that read it. This node never serves one:
    `GET /ledger/checkpoints` always answers an empty list.

        Attributes:
            backup_watermark (int):
            body_hash (str): A 32-byte digest as 64 lower-case hex characters.
            body_hash_verifies (bool): This node's own answer to whether the sealed body re-hashes to `body_hash`.
            checkpoint_seq (int):
            heads (list[LedgerChainHead]):
            node (int):
            signed (bool): Whether a signature is present. The signature's bytes are never served.
            store_seq_high_water (int):
            totals (list[LedgerTotalsCell]):
            wall (int): When it was sealed, in whole seconds.
    """

    backup_watermark: int

    body_hash: str

    body_hash_verifies: bool

    checkpoint_seq: int

    heads: list[LedgerChainHead]

    node: int

    signed: bool

    store_seq_high_water: int

    totals: list[LedgerTotalsCell]

    wall: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.backup_watermark, int) or isinstance(self.backup_watermark, bool):
            raise TypeError("Expected an integer for backup_watermark")
        if self.backup_watermark < 0:
            raise ValueError("backup_watermark must be >= 0")
        if self.backup_watermark > 18446744073709551615:
            raise ValueError("backup_watermark must be <= 18446744073709551615")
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
        if not isinstance(self.store_seq_high_water, int) or isinstance(self.store_seq_high_water, bool):
            raise TypeError("Expected an integer for store_seq_high_water")
        if self.store_seq_high_water < 0:
            raise ValueError("store_seq_high_water must be >= 0")
        if self.store_seq_high_water > 18446744073709551615:
            raise ValueError("store_seq_high_water must be <= 18446744073709551615")
        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.backup_watermark, int) or isinstance(self.backup_watermark, bool):
            raise TypeError("Expected an integer for backup_watermark")
        if self.backup_watermark < 0:
            raise ValueError("backup_watermark must be >= 0")
        if self.backup_watermark > 18446744073709551615:
            raise ValueError("backup_watermark must be <= 18446744073709551615")
        backup_watermark = self.backup_watermark

        body_hash = self.body_hash

        body_hash_verifies = self.body_hash_verifies

        if not isinstance(self.checkpoint_seq, int) or isinstance(self.checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if self.checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if self.checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")
        checkpoint_seq = self.checkpoint_seq

        heads = [heads_item_data.to_dict() for heads_item_data in self.heads]

        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        node = self.node

        signed = self.signed

        if not isinstance(self.store_seq_high_water, int) or isinstance(self.store_seq_high_water, bool):
            raise TypeError("Expected an integer for store_seq_high_water")
        if self.store_seq_high_water < 0:
            raise ValueError("store_seq_high_water must be >= 0")
        if self.store_seq_high_water > 18446744073709551615:
            raise ValueError("store_seq_high_water must be <= 18446744073709551615")
        store_seq_high_water = self.store_seq_high_water

        totals = [totals_item_data.to_dict() for totals_item_data in self.totals]

        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")
        wall = self.wall

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["backup_watermark"] = backup_watermark
        field_dict["body_hash"] = body_hash
        field_dict["body_hash_verifies"] = body_hash_verifies
        field_dict["checkpoint_seq"] = checkpoint_seq
        field_dict["heads"] = heads
        field_dict["node"] = node
        field_dict["signed"] = signed
        field_dict["store_seq_high_water"] = store_seq_high_water
        field_dict["totals"] = totals
        field_dict["wall"] = wall

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerCheckpoint.from_dict requires a mapping")
        d = dict(src_dict)
        backup_watermark = d.pop("backup_watermark")
        if not isinstance(backup_watermark, int) or isinstance(backup_watermark, bool):
            raise TypeError("Expected an integer for backup_watermark")
        if backup_watermark < 0:
            raise ValueError("backup_watermark must be >= 0")
        if backup_watermark > 18446744073709551615:
            raise ValueError("backup_watermark must be <= 18446744073709551615")

        body_hash = d.pop("body_hash")
        if not isinstance(body_hash, str):
            raise TypeError("Expected a string for body_hash")
        if re.fullmatch("^[0-9a-f]{64}$", body_hash) is None:
            raise ValueError("Invalid value for body_hash")

        body_hash_verifies = d.pop("body_hash_verifies")
        if not isinstance(body_hash_verifies, bool):
            raise TypeError("Expected a boolean for body_hash_verifies")

        checkpoint_seq = d.pop("checkpoint_seq")
        if not isinstance(checkpoint_seq, int) or isinstance(checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")

        _heads = d.pop("heads")
        if not isinstance(_heads, list):
            raise TypeError("Expected a list for heads")
        heads = [LedgerChainHead.from_dict(heads_item_data) for heads_item_data in _heads]

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if node < 0:
            raise ValueError("node must be >= 0")
        if node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")

        signed = d.pop("signed")
        if not isinstance(signed, bool):
            raise TypeError("Expected a boolean for signed")

        store_seq_high_water = d.pop("store_seq_high_water")
        if not isinstance(store_seq_high_water, int) or isinstance(store_seq_high_water, bool):
            raise TypeError("Expected an integer for store_seq_high_water")
        if store_seq_high_water < 0:
            raise ValueError("store_seq_high_water must be >= 0")
        if store_seq_high_water > 18446744073709551615:
            raise ValueError("store_seq_high_water must be <= 18446744073709551615")

        _totals = d.pop("totals")
        if not isinstance(_totals, list):
            raise TypeError("Expected a list for totals")
        totals = [LedgerTotalsCell.from_dict(totals_item_data) for totals_item_data in _totals]

        wall = d.pop("wall")
        if not isinstance(wall, int) or isinstance(wall, bool):
            raise TypeError("Expected an integer for wall")
        if wall < 0:
            raise ValueError("wall must be >= 0")
        if wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

        if cls is LedgerCheckpoint:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_checkpoint = cls(
                backup_watermark,
                body_hash,
                body_hash_verifies,
                checkpoint_seq,
                heads,
                node,
                signed,
                store_seq_high_water,
                totals,
                wall,
            )
        else:
            ledger_checkpoint = cls(
                backup_watermark=backup_watermark,
                body_hash=body_hash,
                body_hash_verifies=body_hash_verifies,
                checkpoint_seq=checkpoint_seq,
                heads=heads,
                node=node,
                signed=signed,
                store_seq_high_water=store_seq_high_water,
                totals=totals,
                wall=wall,
            )

        if d or cls is not LedgerCheckpoint:
            ledger_checkpoint.additional_properties = d
        return ledger_checkpoint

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.ledger_chain_head import LedgerChainHead
from ..models.ledger_totals_cell import LedgerTotalsCell
