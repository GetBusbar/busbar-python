from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.ledger_checkpoint import LedgerCheckpoint


T = TypeVar("T", bound="LedgerCheckpoints")


@_attrs_define(repr=False)
class LedgerCheckpoints:
    """`GET /ledger/checkpoints`: always an empty list. Money is the ledger's counts x the rate card,
    computed on every read, so no balance checkpoint is sealed; the shape is kept for clients that read it.

        Attributes:
            checkpoints (list[LedgerCheckpoint]):
    """

    checkpoints: list[LedgerCheckpoint]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checkpoints = [checkpoints_item_data.to_dict() for checkpoints_item_data in self.checkpoints]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["checkpoints"] = checkpoints

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerCheckpoints.from_dict requires a mapping")
        d = dict(src_dict)
        _checkpoints = d.pop("checkpoints")
        if not isinstance(_checkpoints, list):
            raise TypeError("Expected a list for checkpoints")
        checkpoints = [LedgerCheckpoint.from_dict(checkpoints_item_data) for checkpoints_item_data in _checkpoints]

        ledger_checkpoints = cls(
            checkpoints=checkpoints,
        )

        if d or cls is not LedgerCheckpoints:
            ledger_checkpoints.additional_properties = d
        return ledger_checkpoints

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
from ..models.ledger_checkpoint import LedgerCheckpoint
