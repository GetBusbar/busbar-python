from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.ledger_discrepancy import LedgerDiscrepancy
    from ..models.ledger_refused_balance import LedgerRefusedBalance


T = TypeVar("T", bound="LedgerReconciliation")


@_attrs_define(repr=False)
class LedgerReconciliation:
    """`GET /ledger/reconciliation`: whether every key's counts price whole. There is one ledger, so there
    is no second set of figures to be out by: `discrepancies` is always empty, and a key whose counts
    the rate card refused to price is named under `refused`.

        Attributes:
            discrepancies (list[LedgerDiscrepancy]):
            holds (bool): True exactly when `refused` is empty: every key's counts priced against the rate card in
                force. `discrepancies` is always empty.
            refused (list[LedgerRefusedBalance]): Every balance whose counts a present rate card refused to price: its row
                is withheld from
                both sides of the identity, which was not measured over it. Empty is the good answer.
    """

    discrepancies: list[LedgerDiscrepancy]

    holds: bool

    refused: list[LedgerRefusedBalance]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        discrepancies = [discrepancies_item_data.to_dict() for discrepancies_item_data in self.discrepancies]

        holds = self.holds

        refused = [refused_item_data.to_dict() for refused_item_data in self.refused]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["discrepancies"] = discrepancies
        field_dict["holds"] = holds
        field_dict["refused"] = refused

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerReconciliation.from_dict requires a mapping")
        d = dict(src_dict)
        _discrepancies = d.pop("discrepancies")
        if not isinstance(_discrepancies, list):
            raise TypeError("Expected a list for discrepancies")
        discrepancies = [
            LedgerDiscrepancy.from_dict(discrepancies_item_data) for discrepancies_item_data in _discrepancies
        ]

        holds = d.pop("holds")
        if not isinstance(holds, bool):
            raise TypeError("Expected a boolean for holds")

        _refused = d.pop("refused")
        if not isinstance(_refused, list):
            raise TypeError("Expected a list for refused")
        refused = [LedgerRefusedBalance.from_dict(refused_item_data) for refused_item_data in _refused]

        if cls is LedgerReconciliation:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_reconciliation = cls(
                discrepancies,
                holds,
                refused,
            )
        else:
            ledger_reconciliation = cls(
                discrepancies=discrepancies,
                holds=holds,
                refused=refused,
            )

        if d or cls is not LedgerReconciliation:
            ledger_reconciliation.additional_properties = d
        return ledger_reconciliation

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
from ..models.ledger_discrepancy import LedgerDiscrepancy
from ..models.ledger_refused_balance import LedgerRefusedBalance
