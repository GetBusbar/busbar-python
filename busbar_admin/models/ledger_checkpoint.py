from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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

    def to_dict(self) -> dict[str, Any]:
        backup_watermark = self.backup_watermark

        body_hash = self.body_hash

        body_hash_verifies = self.body_hash_verifies

        checkpoint_seq = self.checkpoint_seq

        heads = [heads_item_data.to_dict() for heads_item_data in self.heads]

        node = self.node

        signed = self.signed

        store_seq_high_water = self.store_seq_high_water

        totals = [totals_item_data.to_dict() for totals_item_data in self.totals]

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

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerCheckpoint.from_dict requires a mapping")
        d = dict(src_dict)
        backup_watermark = d.pop("backup_watermark")
        if not isinstance(backup_watermark, int) or isinstance(backup_watermark, bool):
            raise TypeError("Expected an integer for backup_watermark")

        body_hash = d.pop("body_hash")
        if not isinstance(body_hash, str):
            raise TypeError("Expected a string for body_hash")

        body_hash_verifies = d.pop("body_hash_verifies")
        if not isinstance(body_hash_verifies, bool):
            raise TypeError("Expected a boolean for body_hash_verifies")

        checkpoint_seq = d.pop("checkpoint_seq")
        if not isinstance(checkpoint_seq, int) or isinstance(checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")

        _heads = d.pop("heads")
        if not isinstance(_heads, list):
            raise TypeError("Expected a list for heads")
        heads = [LedgerChainHead.from_dict(heads_item_data) for heads_item_data in _heads]

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")

        signed = d.pop("signed")
        if not isinstance(signed, bool):
            raise TypeError("Expected a boolean for signed")

        store_seq_high_water = d.pop("store_seq_high_water")
        if not isinstance(store_seq_high_water, int) or isinstance(store_seq_high_water, bool):
            raise TypeError("Expected an integer for store_seq_high_water")

        _totals = d.pop("totals")
        if not isinstance(_totals, list):
            raise TypeError("Expected a list for totals")
        totals = [LedgerTotalsCell.from_dict(totals_item_data) for totals_item_data in _totals]

        wall = d.pop("wall")
        if not isinstance(wall, int) or isinstance(wall, bool):
            raise TypeError("Expected an integer for wall")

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
