from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _validate_amount, to_standard_json

T = TypeVar("T", bound="LedgerResidual")


@_attrs_define(repr=False)
class LedgerResidual:
    """The spend residual of one row.

    Attributes:
        accounted (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers
            and
            JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
            figure that silently lost its last digits would still look like money.
        amount (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers and
            JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
            figure that silently lost its last digits would still look like money.
        drawn (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers and
            JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
            figure that silently lost its last digits would still look like money.
    """

    accounted: str

    amount: str

    drawn: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_amount(self.accounted, "accounted")
        _validate_amount(self.amount, "amount")
        _validate_amount(self.drawn, "drawn")

    def to_dict(self) -> dict[str, Any]:
        _validate_amount(self.accounted, "accounted")
        accounted = self.accounted

        _validate_amount(self.amount, "amount")
        amount = self.amount

        _validate_amount(self.drawn, "drawn")
        drawn = self.drawn

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["accounted"] = accounted
        field_dict["amount"] = amount
        field_dict["drawn"] = drawn

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerResidual.from_dict requires a mapping")
        d = dict(src_dict)
        accounted = d.pop("accounted")
        if not isinstance(accounted, str):
            raise TypeError("Expected a string for accounted")
        _validate_amount(accounted, "accounted")

        amount = d.pop("amount")
        if not isinstance(amount, str):
            raise TypeError("Expected a string for amount")
        _validate_amount(amount, "amount")

        drawn = d.pop("drawn")
        if not isinstance(drawn, str):
            raise TypeError("Expected a string for drawn")
        _validate_amount(drawn, "drawn")

        if cls is LedgerResidual:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_residual = cls(
                accounted,
                amount,
                drawn,
            )
        else:
            ledger_residual = cls(
                accounted=accounted,
                amount=amount,
                drawn=drawn,
            )

        if d or cls is not LedgerResidual:
            ledger_residual.additional_properties = d
        return ledger_residual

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
