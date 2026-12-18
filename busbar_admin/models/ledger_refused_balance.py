from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LedgerRefusedBalance")


@_attrs_define(repr=False)
class LedgerRefusedBalance:
    """A balance with no figure: a unit's counts on it that the rate card in force refused to price
    (a present rate card silent about a plane's lane or class). The row the balance folds into — the
    same `bucket` and `day` — is withheld from the view that names this. A plugin's ledger thing no entry
    prices is never a refusal: it is recorded and reads at nothing.

        Attributes:
            bucket (str): The balance's bucket.
            day (int): The balance's window, as the unix second it opens at: the `day` of the withheld row.
            dimension (str): The balance's dimension.
            lane (str): The lane that served the unit whose counts refused.
            refusal (str): Why the pricing refused, in its own words.
            scope (str): The balance's scope.
    """

    bucket: str

    day: int

    dimension: str

    lane: str

    refusal: str

    scope: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        if not isinstance(self.day, int) or isinstance(self.day, bool):
            raise TypeError("Expected an integer for day")
        if self.day < 0:
            raise ValueError("day must be >= 0")
        if self.day > 18446744073709551615:
            raise ValueError("day must be <= 18446744073709551615")
        day = self.day

        dimension = self.dimension

        lane = self.lane

        refusal = self.refusal

        scope = self.scope

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["bucket"] = bucket
        field_dict["day"] = day
        field_dict["dimension"] = dimension
        field_dict["lane"] = lane
        field_dict["refusal"] = refusal
        field_dict["scope"] = scope

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerRefusedBalance.from_dict requires a mapping")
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

        dimension = d.pop("dimension")
        if not isinstance(dimension, str):
            raise TypeError("Expected a string for dimension")

        lane = d.pop("lane")
        if not isinstance(lane, str):
            raise TypeError("Expected a string for lane")

        refusal = d.pop("refusal")
        if not isinstance(refusal, str):
            raise TypeError("Expected a string for refusal")

        scope = d.pop("scope")
        if not isinstance(scope, str):
            raise TypeError("Expected a string for scope")

        if cls is LedgerRefusedBalance:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_refused_balance = cls(
                bucket,
                day,
                dimension,
                lane,
                refusal,
                scope,
            )
        else:
            ledger_refused_balance = cls(
                bucket=bucket,
                day=day,
                dimension=dimension,
                lane=lane,
                refusal=refusal,
                scope=scope,
            )

        if d or cls is not LedgerRefusedBalance:
            ledger_refused_balance.additional_properties = d
        return ledger_refused_balance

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
