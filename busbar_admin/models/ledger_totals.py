from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ledger_refused_balance import LedgerRefusedBalance
    from ..models.ledger_totals_row import LedgerTotalsRow


T = TypeVar("T", bound="LedgerTotals")


@_attrs_define(repr=False)
class LedgerTotals:
    """`GET /ledger/totals`: what the ledger's lines come to, per bucket, day, lane and provider.

    Attributes:
        rows (list[LedgerTotalsRow]): The rows, in bucket, day, lane and provider order. A row a `refused` entry names
            is absent.
        refused (list[LedgerRefusedBalance]): Every balance whose counts a present rate card refused to price: its row
            has no figure, so
            it is withheld from `rows` rather than served as the priced remainder. Empty is the good
            answer.
    """

    rows: list[LedgerTotalsRow]

    refused: list[LedgerRefusedBalance]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rows = [rows_item_data.to_dict() for rows_item_data in self.rows]

        refused = [refused_item_data.to_dict() for refused_item_data in self.refused]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["rows"] = rows
        field_dict["refused"] = refused

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerTotals.from_dict requires a mapping")
        d = dict(src_dict)
        rows = [LedgerTotalsRow.from_dict(rows_item_data) for rows_item_data in d.pop("rows")]

        refused = [LedgerRefusedBalance.from_dict(refused_item_data) for refused_item_data in d.pop("refused")]

        if cls is LedgerTotals:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_totals = cls(
                rows,
                refused,
            )
        else:
            ledger_totals = cls(
                rows=rows,
                refused=refused,
            )

        if d or cls is not LedgerTotals:
            ledger_totals.additional_properties = d
        return ledger_totals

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
from ..models.ledger_refused_balance import LedgerRefusedBalance
from ..models.ledger_totals_row import LedgerTotalsRow
