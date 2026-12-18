from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _validate_amount, to_standard_json

T = TypeVar("T", bound="LedgerTotalsCell")


@_attrs_define(repr=False)
class LedgerTotalsCell:
    """One sealed balance, as the checkpoint holds it. Every money figure is an [`Amount`]: a decimal
    integer string, in the unit the cell's `dimension` names (`nano-units`, 1e-9 of the cost unit,
    is the only money dimension this node names). This node never serves a checkpoint:
    `GET /ledger/checkpoints` always answers an empty list.

        Attributes:
            adjustments (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers
                and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            bucket (str):
            budget (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            cross_window_transfers (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in
                128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            dimension (str):
            disputed (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers
                and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            drawn (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            oldest_dispute_age_secs (int):
            oldest_open_hold_age_secs (int):
            open_dispute_count (int):
            open_holds (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers
                and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            open_slice_remainders (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in
                128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            overdraft_carried_in (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit
                integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            overdraft_carried_out (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in
                128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            released (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers
                and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            scope (str):
            settled (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            unreconciled (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit
                integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            window (int): The window's opening instant, in whole seconds.
    """

    adjustments: str

    bucket: str

    budget: str

    cross_window_transfers: str

    dimension: str

    disputed: str

    drawn: str

    oldest_dispute_age_secs: int

    oldest_open_hold_age_secs: int

    open_dispute_count: int

    open_holds: str

    open_slice_remainders: str

    overdraft_carried_in: str

    overdraft_carried_out: str

    released: str

    scope: str

    settled: str

    unreconciled: str

    window: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_amount(self.adjustments, "adjustments")
        _validate_amount(self.budget, "budget")
        _validate_amount(self.cross_window_transfers, "cross_window_transfers")
        _validate_amount(self.disputed, "disputed")
        _validate_amount(self.drawn, "drawn")
        if not isinstance(self.oldest_dispute_age_secs, int) or isinstance(self.oldest_dispute_age_secs, bool):
            raise TypeError("Expected an integer for oldest_dispute_age_secs")
        if self.oldest_dispute_age_secs < 0:
            raise ValueError("oldest_dispute_age_secs must be >= 0")
        if self.oldest_dispute_age_secs > 18446744073709551615:
            raise ValueError("oldest_dispute_age_secs must be <= 18446744073709551615")
        if not isinstance(self.oldest_open_hold_age_secs, int) or isinstance(self.oldest_open_hold_age_secs, bool):
            raise TypeError("Expected an integer for oldest_open_hold_age_secs")
        if self.oldest_open_hold_age_secs < 0:
            raise ValueError("oldest_open_hold_age_secs must be >= 0")
        if self.oldest_open_hold_age_secs > 18446744073709551615:
            raise ValueError("oldest_open_hold_age_secs must be <= 18446744073709551615")
        if not isinstance(self.open_dispute_count, int) or isinstance(self.open_dispute_count, bool):
            raise TypeError("Expected an integer for open_dispute_count")
        if self.open_dispute_count < 0:
            raise ValueError("open_dispute_count must be >= 0")
        if self.open_dispute_count > 18446744073709551615:
            raise ValueError("open_dispute_count must be <= 18446744073709551615")
        _validate_amount(self.open_holds, "open_holds")
        _validate_amount(self.open_slice_remainders, "open_slice_remainders")
        _validate_amount(self.overdraft_carried_in, "overdraft_carried_in")
        _validate_amount(self.overdraft_carried_out, "overdraft_carried_out")
        _validate_amount(self.released, "released")
        _validate_amount(self.settled, "settled")
        _validate_amount(self.unreconciled, "unreconciled")
        if not isinstance(self.window, int) or isinstance(self.window, bool):
            raise TypeError("Expected an integer for window")
        if self.window < 0:
            raise ValueError("window must be >= 0")
        if self.window > 18446744073709551615:
            raise ValueError("window must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        _validate_amount(self.adjustments, "adjustments")
        adjustments = self.adjustments

        bucket = self.bucket

        _validate_amount(self.budget, "budget")
        budget = self.budget

        _validate_amount(self.cross_window_transfers, "cross_window_transfers")
        cross_window_transfers = self.cross_window_transfers

        dimension = self.dimension

        _validate_amount(self.disputed, "disputed")
        disputed = self.disputed

        _validate_amount(self.drawn, "drawn")
        drawn = self.drawn

        if not isinstance(self.oldest_dispute_age_secs, int) or isinstance(self.oldest_dispute_age_secs, bool):
            raise TypeError("Expected an integer for oldest_dispute_age_secs")
        if self.oldest_dispute_age_secs < 0:
            raise ValueError("oldest_dispute_age_secs must be >= 0")
        if self.oldest_dispute_age_secs > 18446744073709551615:
            raise ValueError("oldest_dispute_age_secs must be <= 18446744073709551615")
        oldest_dispute_age_secs = self.oldest_dispute_age_secs

        if not isinstance(self.oldest_open_hold_age_secs, int) or isinstance(self.oldest_open_hold_age_secs, bool):
            raise TypeError("Expected an integer for oldest_open_hold_age_secs")
        if self.oldest_open_hold_age_secs < 0:
            raise ValueError("oldest_open_hold_age_secs must be >= 0")
        if self.oldest_open_hold_age_secs > 18446744073709551615:
            raise ValueError("oldest_open_hold_age_secs must be <= 18446744073709551615")
        oldest_open_hold_age_secs = self.oldest_open_hold_age_secs

        if not isinstance(self.open_dispute_count, int) or isinstance(self.open_dispute_count, bool):
            raise TypeError("Expected an integer for open_dispute_count")
        if self.open_dispute_count < 0:
            raise ValueError("open_dispute_count must be >= 0")
        if self.open_dispute_count > 18446744073709551615:
            raise ValueError("open_dispute_count must be <= 18446744073709551615")
        open_dispute_count = self.open_dispute_count

        _validate_amount(self.open_holds, "open_holds")
        open_holds = self.open_holds

        _validate_amount(self.open_slice_remainders, "open_slice_remainders")
        open_slice_remainders = self.open_slice_remainders

        _validate_amount(self.overdraft_carried_in, "overdraft_carried_in")
        overdraft_carried_in = self.overdraft_carried_in

        _validate_amount(self.overdraft_carried_out, "overdraft_carried_out")
        overdraft_carried_out = self.overdraft_carried_out

        _validate_amount(self.released, "released")
        released = self.released

        scope = self.scope

        _validate_amount(self.settled, "settled")
        settled = self.settled

        _validate_amount(self.unreconciled, "unreconciled")
        unreconciled = self.unreconciled

        if not isinstance(self.window, int) or isinstance(self.window, bool):
            raise TypeError("Expected an integer for window")
        if self.window < 0:
            raise ValueError("window must be >= 0")
        if self.window > 18446744073709551615:
            raise ValueError("window must be <= 18446744073709551615")
        window = self.window

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["adjustments"] = adjustments
        field_dict["bucket"] = bucket
        field_dict["budget"] = budget
        field_dict["cross_window_transfers"] = cross_window_transfers
        field_dict["dimension"] = dimension
        field_dict["disputed"] = disputed
        field_dict["drawn"] = drawn
        field_dict["oldest_dispute_age_secs"] = oldest_dispute_age_secs
        field_dict["oldest_open_hold_age_secs"] = oldest_open_hold_age_secs
        field_dict["open_dispute_count"] = open_dispute_count
        field_dict["open_holds"] = open_holds
        field_dict["open_slice_remainders"] = open_slice_remainders
        field_dict["overdraft_carried_in"] = overdraft_carried_in
        field_dict["overdraft_carried_out"] = overdraft_carried_out
        field_dict["released"] = released
        field_dict["scope"] = scope
        field_dict["settled"] = settled
        field_dict["unreconciled"] = unreconciled
        field_dict["window"] = window

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerTotalsCell.from_dict requires a mapping")
        d = dict(src_dict)
        adjustments = d.pop("adjustments")
        if not isinstance(adjustments, str):
            raise TypeError("Expected a string for adjustments")
        _validate_amount(adjustments, "adjustments")

        bucket = d.pop("bucket")
        if not isinstance(bucket, str):
            raise TypeError("Expected a string for bucket")

        budget = d.pop("budget")
        if not isinstance(budget, str):
            raise TypeError("Expected a string for budget")
        _validate_amount(budget, "budget")

        cross_window_transfers = d.pop("cross_window_transfers")
        if not isinstance(cross_window_transfers, str):
            raise TypeError("Expected a string for cross_window_transfers")
        _validate_amount(cross_window_transfers, "cross_window_transfers")

        dimension = d.pop("dimension")
        if not isinstance(dimension, str):
            raise TypeError("Expected a string for dimension")

        disputed = d.pop("disputed")
        if not isinstance(disputed, str):
            raise TypeError("Expected a string for disputed")
        _validate_amount(disputed, "disputed")

        drawn = d.pop("drawn")
        if not isinstance(drawn, str):
            raise TypeError("Expected a string for drawn")
        _validate_amount(drawn, "drawn")

        oldest_dispute_age_secs = d.pop("oldest_dispute_age_secs")
        if not isinstance(oldest_dispute_age_secs, int) or isinstance(oldest_dispute_age_secs, bool):
            raise TypeError("Expected an integer for oldest_dispute_age_secs")
        if oldest_dispute_age_secs < 0:
            raise ValueError("oldest_dispute_age_secs must be >= 0")
        if oldest_dispute_age_secs > 18446744073709551615:
            raise ValueError("oldest_dispute_age_secs must be <= 18446744073709551615")

        oldest_open_hold_age_secs = d.pop("oldest_open_hold_age_secs")
        if not isinstance(oldest_open_hold_age_secs, int) or isinstance(oldest_open_hold_age_secs, bool):
            raise TypeError("Expected an integer for oldest_open_hold_age_secs")
        if oldest_open_hold_age_secs < 0:
            raise ValueError("oldest_open_hold_age_secs must be >= 0")
        if oldest_open_hold_age_secs > 18446744073709551615:
            raise ValueError("oldest_open_hold_age_secs must be <= 18446744073709551615")

        open_dispute_count = d.pop("open_dispute_count")
        if not isinstance(open_dispute_count, int) or isinstance(open_dispute_count, bool):
            raise TypeError("Expected an integer for open_dispute_count")
        if open_dispute_count < 0:
            raise ValueError("open_dispute_count must be >= 0")
        if open_dispute_count > 18446744073709551615:
            raise ValueError("open_dispute_count must be <= 18446744073709551615")

        open_holds = d.pop("open_holds")
        if not isinstance(open_holds, str):
            raise TypeError("Expected a string for open_holds")
        _validate_amount(open_holds, "open_holds")

        open_slice_remainders = d.pop("open_slice_remainders")
        if not isinstance(open_slice_remainders, str):
            raise TypeError("Expected a string for open_slice_remainders")
        _validate_amount(open_slice_remainders, "open_slice_remainders")

        overdraft_carried_in = d.pop("overdraft_carried_in")
        if not isinstance(overdraft_carried_in, str):
            raise TypeError("Expected a string for overdraft_carried_in")
        _validate_amount(overdraft_carried_in, "overdraft_carried_in")

        overdraft_carried_out = d.pop("overdraft_carried_out")
        if not isinstance(overdraft_carried_out, str):
            raise TypeError("Expected a string for overdraft_carried_out")
        _validate_amount(overdraft_carried_out, "overdraft_carried_out")

        released = d.pop("released")
        if not isinstance(released, str):
            raise TypeError("Expected a string for released")
        _validate_amount(released, "released")

        scope = d.pop("scope")
        if not isinstance(scope, str):
            raise TypeError("Expected a string for scope")

        settled = d.pop("settled")
        if not isinstance(settled, str):
            raise TypeError("Expected a string for settled")
        _validate_amount(settled, "settled")

        unreconciled = d.pop("unreconciled")
        if not isinstance(unreconciled, str):
            raise TypeError("Expected a string for unreconciled")
        _validate_amount(unreconciled, "unreconciled")

        window = d.pop("window")
        if not isinstance(window, int) or isinstance(window, bool):
            raise TypeError("Expected an integer for window")
        if window < 0:
            raise ValueError("window must be >= 0")
        if window > 18446744073709551615:
            raise ValueError("window must be <= 18446744073709551615")

        if cls is LedgerTotalsCell:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_totals_cell = cls(
                adjustments,
                bucket,
                budget,
                cross_window_transfers,
                dimension,
                disputed,
                drawn,
                oldest_dispute_age_secs,
                oldest_open_hold_age_secs,
                open_dispute_count,
                open_holds,
                open_slice_remainders,
                overdraft_carried_in,
                overdraft_carried_out,
                released,
                scope,
                settled,
                unreconciled,
                window,
            )
        else:
            ledger_totals_cell = cls(
                adjustments=adjustments,
                bucket=bucket,
                budget=budget,
                cross_window_transfers=cross_window_transfers,
                dimension=dimension,
                disputed=disputed,
                drawn=drawn,
                oldest_dispute_age_secs=oldest_dispute_age_secs,
                oldest_open_hold_age_secs=oldest_open_hold_age_secs,
                open_dispute_count=open_dispute_count,
                open_holds=open_holds,
                open_slice_remainders=open_slice_remainders,
                overdraft_carried_in=overdraft_carried_in,
                overdraft_carried_out=overdraft_carried_out,
                released=released,
                scope=scope,
                settled=settled,
                unreconciled=unreconciled,
                window=window,
            )

        if d or cls is not LedgerTotalsCell:
            ledger_totals_cell.additional_properties = d
        return ledger_totals_cell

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
