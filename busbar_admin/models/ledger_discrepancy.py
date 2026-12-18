from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.ledger_residual import LedgerResidual


T = TypeVar("T", bound="LedgerDiscrepancy")


@_attrs_define(repr=False)
class LedgerDiscrepancy:
    """The shape of a row on which an identity would not hold, kept for clients that read it. This node
    never serves one: `discrepancies` is always empty.

        Attributes:
            bucket (str):
            day (int):
            lane (str):
            ledger_fee_count (int): What the ledger's postings charged fees for on this row.
            legacy_billable_requests (int): What the previous release's row says was billable.
            provider (str):
            residual (LedgerResidual): The spend residual of one row.
    """

    bucket: str

    day: int

    lane: str

    ledger_fee_count: int

    legacy_billable_requests: int

    provider: str

    residual: LedgerResidual

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")
        if not isinstance(self.ledger_fee_count, int) or isinstance(self.ledger_fee_count, bool):
            raise TypeError("Expected an integer for ledger_fee_count")
        if self.ledger_fee_count < 0:
            raise ValueError("ledger_fee_count must be >= 0")
        if self.ledger_fee_count > 18446744073709551615:
            raise ValueError("ledger_fee_count must be <= 18446744073709551615")
        if not isinstance(self.legacy_billable_requests, int) or isinstance(self.legacy_billable_requests, bool):
            raise TypeError("Expected an integer for legacy_billable_requests")
        if self.legacy_billable_requests < 0:
            raise ValueError("legacy_billable_requests must be >= 0")
        if self.legacy_billable_requests > 18446744073709551615:
            raise ValueError("legacy_billable_requests must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")
        day = self.day

        lane = self.lane

        if not isinstance(self.ledger_fee_count, int) or isinstance(self.ledger_fee_count, bool):
            raise TypeError("Expected an integer for ledger_fee_count")
        if self.ledger_fee_count < 0:
            raise ValueError("ledger_fee_count must be >= 0")
        if self.ledger_fee_count > 18446744073709551615:
            raise ValueError("ledger_fee_count must be <= 18446744073709551615")
        ledger_fee_count = self.ledger_fee_count

        if not isinstance(self.legacy_billable_requests, int) or isinstance(self.legacy_billable_requests, bool):
            raise TypeError("Expected an integer for legacy_billable_requests")
        if self.legacy_billable_requests < 0:
            raise ValueError("legacy_billable_requests must be >= 0")
        if self.legacy_billable_requests > 18446744073709551615:
            raise ValueError("legacy_billable_requests must be <= 18446744073709551615")
        legacy_billable_requests = self.legacy_billable_requests

        provider = self.provider

        residual = self.residual.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["bucket"] = bucket
        field_dict["day"] = day
        field_dict["lane"] = lane
        field_dict["ledger_fee_count"] = ledger_fee_count
        field_dict["legacy_billable_requests"] = legacy_billable_requests
        field_dict["provider"] = provider
        field_dict["residual"] = residual

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerDiscrepancy.from_dict requires a mapping")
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

        lane = d.pop("lane")
        if not isinstance(lane, str):
            raise TypeError("Expected a string for lane")

        ledger_fee_count = d.pop("ledger_fee_count")
        if not isinstance(ledger_fee_count, int) or isinstance(ledger_fee_count, bool):
            raise TypeError("Expected an integer for ledger_fee_count")
        if ledger_fee_count < 0:
            raise ValueError("ledger_fee_count must be >= 0")
        if ledger_fee_count > 18446744073709551615:
            raise ValueError("ledger_fee_count must be <= 18446744073709551615")

        legacy_billable_requests = d.pop("legacy_billable_requests")
        if not isinstance(legacy_billable_requests, int) or isinstance(legacy_billable_requests, bool):
            raise TypeError("Expected an integer for legacy_billable_requests")
        if legacy_billable_requests < 0:
            raise ValueError("legacy_billable_requests must be >= 0")
        if legacy_billable_requests > 18446744073709551615:
            raise ValueError("legacy_billable_requests must be <= 18446744073709551615")

        provider = d.pop("provider")
        if not isinstance(provider, str):
            raise TypeError("Expected a string for provider")

        residual = LedgerResidual.from_dict(d.pop("residual"))

        if cls is LedgerDiscrepancy:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_discrepancy = cls(
                bucket,
                day,
                lane,
                ledger_fee_count,
                legacy_billable_requests,
                provider,
                residual,
            )
        else:
            ledger_discrepancy = cls(
                bucket=bucket,
                day=day,
                lane=lane,
                ledger_fee_count=ledger_fee_count,
                legacy_billable_requests=legacy_billable_requests,
                provider=provider,
                residual=residual,
            )

        if d or cls is not LedgerDiscrepancy:
            ledger_discrepancy.additional_properties = d
        return ledger_discrepancy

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
from ..models.ledger_residual import LedgerResidual
