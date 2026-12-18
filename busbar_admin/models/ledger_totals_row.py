from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _validate_amount, to_standard_json

T = TypeVar("T", bound="LedgerTotalsRow")


@_attrs_define(repr=False)
class LedgerTotalsRow:
    """One row of `GET /ledger/totals`. The row width is the reconciliation's, so a discrepancy found
    on one endpoint is looked up on the other by the same four-part name.

        Attributes:
            bucket (str): Whose budget the usage was attributed to.
            day (int): The UTC-day bucket, as the unix second it opens at.
            fee_count (int): One per billable client request on this row.
            lane (str): The serving lane's configured member name (empty where the node keeps no finer width).
            priced_micros (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit
                integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            priced_nanos (str): A money figure: a decimal integer carried as TEXT. The ledger keeps money in 128-bit
                integers and
                JSON's number is a double, exact only to 2^53; a nano-unit total passes that on a busy day, and a
                figure that silently lost its last digits would still look like money.
            provider (str): The serving lane's provider (empty where the node keeps no finer width).
    """

    bucket: str

    day: int

    fee_count: int

    lane: str

    priced_micros: str

    priced_nanos: str

    provider: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")
        if not isinstance(self.fee_count, int) or isinstance(self.fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if self.fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if self.fee_count > 18446744073709551615:
            raise ValueError("fee_count must be <= 18446744073709551615")
        _validate_amount(self.priced_micros, "priced_micros")
        _validate_amount(self.priced_nanos, "priced_nanos")

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")
        day = self.day

        if not isinstance(self.fee_count, int) or isinstance(self.fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if self.fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if self.fee_count > 18446744073709551615:
            raise ValueError("fee_count must be <= 18446744073709551615")
        fee_count = self.fee_count

        lane = self.lane

        _validate_amount(self.priced_micros, "priced_micros")
        priced_micros = self.priced_micros

        _validate_amount(self.priced_nanos, "priced_nanos")
        priced_nanos = self.priced_nanos

        provider = self.provider

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["bucket"] = bucket
        field_dict["day"] = day
        field_dict["fee_count"] = fee_count
        field_dict["lane"] = lane
        field_dict["priced_micros"] = priced_micros
        field_dict["priced_nanos"] = priced_nanos
        field_dict["provider"] = provider

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerTotalsRow.from_dict requires a mapping")
        d = dict(src_dict)
        bucket = d.pop("bucket")
        if not isinstance(bucket, str):
            raise TypeError("Expected a string for bucket")

        day = d.pop("day")
        if not isinstance(day, int) or isinstance(day, bool):
            raise TypeError("Expected an integer for day")
        if day < 0:
            raise ValueError("day must be >= 0")
        if day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")

        fee_count = d.pop("fee_count")
        if not isinstance(fee_count, int) or isinstance(fee_count, bool):
            raise TypeError("Expected an integer for fee_count")
        if fee_count < 0:
            raise ValueError("fee_count must be >= 0")
        if fee_count > 18446744073709551615:
            raise ValueError("fee_count must be <= 18446744073709551615")

        lane = d.pop("lane")
        if not isinstance(lane, str):
            raise TypeError("Expected a string for lane")

        priced_micros = d.pop("priced_micros")
        if not isinstance(priced_micros, str):
            raise TypeError("Expected a string for priced_micros")
        _validate_amount(priced_micros, "priced_micros")

        priced_nanos = d.pop("priced_nanos")
        if not isinstance(priced_nanos, str):
            raise TypeError("Expected a string for priced_nanos")
        _validate_amount(priced_nanos, "priced_nanos")

        provider = d.pop("provider")
        if not isinstance(provider, str):
            raise TypeError("Expected a string for provider")

        if cls is LedgerTotalsRow:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_totals_row = cls(
                bucket,
                day,
                fee_count,
                lane,
                priced_micros,
                priced_nanos,
                provider,
            )
        else:
            ledger_totals_row = cls(
                bucket=bucket,
                day=day,
                fee_count=fee_count,
                lane=lane,
                priced_micros=priced_micros,
                priced_nanos=priced_nanos,
                provider=provider,
            )

        if d or cls is not LedgerTotalsRow:
            ledger_totals_row.additional_properties = d
        return ledger_totals_row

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
