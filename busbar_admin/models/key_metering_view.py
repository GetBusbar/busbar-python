from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, to_standard_json

if TYPE_CHECKING:
    from ..models.unit_count_view import UnitCountView


T = TypeVar("T", bound="KeyMeteringView")


def _parse_group(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for group")
    return cast("None | str", data)


def _parse_rate_headroom(data: object) -> Decimal | float | int | None:
    if data is None:
        return data
    if not (isinstance(data, _JSON_NUMBER_TYPES) and not isinstance(data, bool)):
        raise TypeError("Invalid value for rate_headroom")
    return cast("Decimal | float | int | None", data)


@_attrs_define(repr=False)
class KeyMeteringView:
    """`GET /keys/{id}/usage`: the key's all-time attribution counters (a 1.5.0 key bucket accrues in
    the `total` window; limits live on the bound group's own windows) plus the fraction of the
    tightest `requests` or unit limit across the group chain remaining (`null` = no such limit).

        Attributes:
            as_of (int):
            budget_period (str): Always `"total"` (the key attribution window).
            group (None | str): The bound `groups:` entry (`null` = unlimited key).
            id (str):
            rate_headroom (float | None):
            requests (int):
            spend_cents (int): The key's spend, derived at read time from its ledger counts (each priced at the rate card
                in force when it was earned, plus the flat per-request fee), in minor units (hundredths of
                the cost unit), as a JSON integer truncated toward zero from the exact sum.
            units (list[UnitCountView]): The key's count of each sum a plane declares, in the unit list's order, under the
                name the
                plane declares it.
            window_start (int): Always `0` (the all-time window start).
    """

    as_of: int

    budget_period: str

    group: None | str

    id: str

    rate_headroom: Decimal | float | int | None

    requests: int

    spend_cents: int

    units: list[UnitCountView]

    window_start: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")
        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")
        if not isinstance(self.spend_cents, int) or isinstance(self.spend_cents, bool):
            raise TypeError("Expected an integer for spend_cents")
        if self.spend_cents < -9223372036854775808:
            raise ValueError("spend_cents must be >= -9223372036854775808")
        if self.spend_cents > 9223372036854775807:
            raise ValueError("spend_cents must be <= 9223372036854775807")
        if not isinstance(self.window_start, int) or isinstance(self.window_start, bool):
            raise TypeError("Expected an integer for window_start")
        if self.window_start < 0:
            raise ValueError("window_start must be >= 0")
        if self.window_start > 18446744073709551615:
            raise ValueError("window_start must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")
        as_of = self.as_of

        budget_period = self.budget_period

        group: None | str
        group = self.group

        id = self.id

        rate_headroom: Decimal | float | int | None
        rate_headroom = self.rate_headroom

        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")
        requests = self.requests

        if not isinstance(self.spend_cents, int) or isinstance(self.spend_cents, bool):
            raise TypeError("Expected an integer for spend_cents")
        if self.spend_cents < -9223372036854775808:
            raise ValueError("spend_cents must be >= -9223372036854775808")
        if self.spend_cents > 9223372036854775807:
            raise ValueError("spend_cents must be <= 9223372036854775807")
        spend_cents = self.spend_cents

        units = [units_item_data.to_dict() for units_item_data in self.units]

        if not isinstance(self.window_start, int) or isinstance(self.window_start, bool):
            raise TypeError("Expected an integer for window_start")
        if self.window_start < 0:
            raise ValueError("window_start must be >= 0")
        if self.window_start > 18446744073709551615:
            raise ValueError("window_start must be <= 18446744073709551615")
        window_start = self.window_start

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["as_of"] = as_of
        field_dict["budget_period"] = budget_period
        field_dict["group"] = group
        field_dict["id"] = id
        field_dict["rate_headroom"] = rate_headroom
        field_dict["requests"] = requests
        field_dict["spend_cents"] = spend_cents
        field_dict["units"] = units
        field_dict["window_start"] = window_start

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyMeteringView.from_dict requires a mapping")
        d = dict(src_dict)
        as_of = d.pop("as_of")
        if not isinstance(as_of, int) or isinstance(as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if as_of < 0:
            raise ValueError("as_of must be >= 0")
        if as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

        budget_period = d.pop("budget_period")
        if not isinstance(budget_period, str):
            raise TypeError("Expected a string for budget_period")

        group = _parse_group(d.pop("group"))

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        rate_headroom = _parse_rate_headroom(d.pop("rate_headroom"))

        requests = d.pop("requests")
        if not isinstance(requests, int) or isinstance(requests, bool):
            raise TypeError("Expected an integer for requests")
        if requests < 0:
            raise ValueError("requests must be >= 0")
        if requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")

        spend_cents = d.pop("spend_cents")
        if not isinstance(spend_cents, int) or isinstance(spend_cents, bool):
            raise TypeError("Expected an integer for spend_cents")
        if spend_cents < -9223372036854775808:
            raise ValueError("spend_cents must be >= -9223372036854775808")
        if spend_cents > 9223372036854775807:
            raise ValueError("spend_cents must be <= 9223372036854775807")

        _units = d.pop("units")
        if not isinstance(_units, list):
            raise TypeError("Expected a list for units")
        units = [UnitCountView.from_dict(units_item_data) for units_item_data in _units]

        window_start = d.pop("window_start")
        if not isinstance(window_start, int) or isinstance(window_start, bool):
            raise TypeError("Expected an integer for window_start")
        if window_start < 0:
            raise ValueError("window_start must be >= 0")
        if window_start > 18446744073709551615:
            raise ValueError("window_start must be <= 18446744073709551615")

        if cls is KeyMeteringView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_metering_view = cls(
                as_of,
                budget_period,
                group,
                id,
                rate_headroom,
                requests,
                spend_cents,
                units,
                window_start,
            )
        else:
            key_metering_view = cls(
                as_of=as_of,
                budget_period=budget_period,
                group=group,
                id=id,
                rate_headroom=rate_headroom,
                requests=requests,
                spend_cents=spend_cents,
                units=units,
                window_start=window_start,
            )

        if d or cls is not KeyMeteringView:
            key_metering_view.additional_properties = d
        return key_metering_view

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
from ..models.unit_count_view import UnitCountView
