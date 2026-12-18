from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.amend_rate_row import AmendRateRow


T = TypeVar("T", bound="AmendRateHistoryReq")


def _parse_per_request_fee(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for per_request_fee")
    return cast("int | None | Unset", data)


def _parse_plane(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for plane")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class AmendRateHistoryReq:
    """`POST /ledger/amend-rate-history`: a back-dated correction to the dated rate-card
    history. It out-ranks the entry it corrects and rewrites nothing.

        Attributes:
            effective_from (int): The start of the corrected window, in the history's instant scale (milliseconds).
            effective_until (int): The end of the corrected window. Required: it must lie strictly after
                `effective_from` and not after the request's arrival. Absent or null is refused.
            reason (str): Why. Required and non-empty; the record keeps its SHA-256, not the text.
            per_request_fee (int | None | Unset): The corrected flat per-request fee, in minor units (hundredths of the cost
                unit), as a JSON
                integer. Never negative.
            plane (None | str | Unset): The plane registry key (e.g. `<plane>`) whose own request fee (its block's
                `fees.per_request`)
                `per_request_fee` corrects; requires `per_request_fee`. Absent or null: the flat fee, which
                only a rate card with a flat fee holds (1.5.5 history); a rate card whose request fees are
                its planes' refuses a correction naming no plane, and a plane the rate card holds nothing
                for is refused.
            rates (list[AmendRateRow] | Unset): The corrected rates. A correction must move at least one figure: a rate here
                or the fee.
    """

    effective_from: int

    effective_until: int

    reason: str

    per_request_fee: int | None | Unset = UNSET

    plane: None | str | Unset = UNSET

    rates: list[AmendRateRow] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")
        if not isinstance(self.effective_until, int) or isinstance(self.effective_until, bool):
            raise TypeError("Expected an integer for effective_until")
        if self.effective_until < 0:
            raise ValueError("effective_until must be >= 0")
        if self.effective_until > 18446744073709551615:
            raise ValueError("effective_until must be <= 18446744073709551615")
        if not isinstance(self.per_request_fee, Unset) and self.per_request_fee is not None:
            if not isinstance(self.per_request_fee, int) or isinstance(self.per_request_fee, bool):
                raise TypeError("Expected an integer for per_request_fee")
            if self.per_request_fee < 0:
                raise ValueError("per_request_fee must be >= 0")
            if self.per_request_fee > 18446744073709551615:
                raise ValueError("per_request_fee must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")
        effective_from = self.effective_from

        if not isinstance(self.effective_until, int) or isinstance(self.effective_until, bool):
            raise TypeError("Expected an integer for effective_until")
        if self.effective_until < 0:
            raise ValueError("effective_until must be >= 0")
        if self.effective_until > 18446744073709551615:
            raise ValueError("effective_until must be <= 18446744073709551615")
        effective_until = self.effective_until

        reason = self.reason

        if not isinstance(self.per_request_fee, Unset) and self.per_request_fee is not None:
            if not isinstance(self.per_request_fee, int) or isinstance(self.per_request_fee, bool):
                raise TypeError("Expected an integer for per_request_fee")
            if self.per_request_fee < 0:
                raise ValueError("per_request_fee must be >= 0")
            if self.per_request_fee > 18446744073709551615:
                raise ValueError("per_request_fee must be <= 18446744073709551615")
        per_request_fee: int | None | Unset
        if isinstance(self.per_request_fee, Unset):
            per_request_fee = UNSET
        else:
            per_request_fee = self.per_request_fee

        plane: None | str | Unset
        if isinstance(self.plane, Unset):
            plane = UNSET
        else:
            plane = self.plane

        rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = [rates_item_data.to_dict() for rates_item_data in self.rates]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["effective_from"] = effective_from
        field_dict["effective_until"] = effective_until
        field_dict["reason"] = reason
        if not isinstance(per_request_fee, Unset):
            field_dict["per_request_fee"] = per_request_fee
        if not isinstance(plane, Unset):
            field_dict["plane"] = plane
        if not isinstance(rates, Unset):
            field_dict["rates"] = rates

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AmendRateHistoryReq.from_dict requires a mapping")
        d = dict(src_dict)
        effective_from = d.pop("effective_from")
        if not isinstance(effective_from, int) or isinstance(effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")

        effective_until = d.pop("effective_until")
        if not isinstance(effective_until, int) or isinstance(effective_until, bool):
            raise TypeError("Expected an integer for effective_until")
        if effective_until < 0:
            raise ValueError("effective_until must be >= 0")
        if effective_until > 18446744073709551615:
            raise ValueError("effective_until must be <= 18446744073709551615")

        reason = d.pop("reason")
        if not isinstance(reason, str):
            raise TypeError("Expected a string for reason")

        per_request_fee = _parse_per_request_fee(d.pop("per_request_fee", UNSET))

        if not isinstance(per_request_fee, Unset) and per_request_fee is not None:
            if not isinstance(per_request_fee, int) or isinstance(per_request_fee, bool):
                raise TypeError("Expected an integer for per_request_fee")
            if per_request_fee < 0:
                raise ValueError("per_request_fee must be >= 0")
            if per_request_fee > 18446744073709551615:
                raise ValueError("per_request_fee must be <= 18446744073709551615")

        plane = _parse_plane(d.pop("plane", UNSET))

        _rates = d.pop("rates", UNSET)
        rates: list[AmendRateRow] | Unset = UNSET
        if _rates is not UNSET:
            if not isinstance(_rates, list):
                raise TypeError("Expected a list for rates")
            rates = [AmendRateRow.from_dict(rates_item_data) for rates_item_data in _rates]

        if cls is AmendRateHistoryReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            amend_rate_history_req = cls(
                effective_from,
                effective_until,
                reason,
                per_request_fee,
                plane,
                rates,
            )
        else:
            amend_rate_history_req = cls(
                effective_from=effective_from,
                effective_until=effective_until,
                reason=reason,
                per_request_fee=per_request_fee,
                plane=plane,
                rates=rates,
            )

        if d or cls is not AmendRateHistoryReq:
            amend_rate_history_req.additional_properties = d
        return amend_rate_history_req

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
from ..models.amend_rate_row import AmendRateRow
