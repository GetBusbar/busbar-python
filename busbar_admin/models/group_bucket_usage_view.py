from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.unit_cap_view import UnitCapView
    from ..models.unit_count_view import UnitCountView


T = TypeVar("T", bound="GroupBucketUsageView")


def _parse_budget_cap(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for budget_cap")
    return cast("int | None | Unset", data)


def _parse_budget_remaining_cents(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for budget_remaining_cents")
    return cast("int | None | Unset", data)


def _parse_member_set(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for member_set")
    return cast("None | str | Unset", data)


def _parse_requests_cap(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for requests_cap")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class GroupBucketUsageView:
    """One `(window, set?)` enforcement bucket's usage vs caps inside a [`GroupUsageView`].

    Attributes:
        requests (int): Requests admitted this window (the requests-limit truth: failures are not refunded).
        spend_cents (int): Spend derived at read time from the ledger's counts, each priced at the rate card in force
            when it was earned, in minor units (hundredths of the cost unit), as a JSON integer
            truncated toward zero from the exact sum.
        unit_caps (list[UnitCapView]): Every count cap the bucket enforces, by its unit's name (empty when it caps
            none).
        units (list[UnitCountView]): The bucket's count this window of each sum a plane declares, in the unit list's
            order,
            under the name the plane declares it.
        window (str): The accounting window: `minute` | `hour` | `day` | `month` | `total`.
        budget_cap (int | None | Unset): The budget cap, in minor units (hundredths of the cost unit), as configured;
            compared with
            `spend_cents`.
        budget_remaining_cents (int | None | Unset): Minor units left under `budget_cap` (floored at 0); absent when no
            budget cap is set.
        member_set (None | str | Unset): The member-set scope for a set-qualified bucket; absent for a group-wide
            bucket.
        requests_cap (int | None | Unset): The bucket's caps, when configured (absent = uncapped on that metric).
    """

    requests: int

    spend_cents: int

    unit_caps: list[UnitCapView]

    units: list[UnitCountView]

    window: str

    budget_cap: int | None | Unset = UNSET

    budget_remaining_cents: int | None | Unset = UNSET

    member_set: None | str | Unset = UNSET

    requests_cap: int | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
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
        if not isinstance(self.budget_cap, Unset) and self.budget_cap is not None:
            if not isinstance(self.budget_cap, int) or isinstance(self.budget_cap, bool):
                raise TypeError("Expected an integer for budget_cap")
            if self.budget_cap < -9223372036854775808:
                raise ValueError("budget_cap must be >= -9223372036854775808")
            if self.budget_cap > 9223372036854775807:
                raise ValueError("budget_cap must be <= 9223372036854775807")
        if not isinstance(self.budget_remaining_cents, Unset) and self.budget_remaining_cents is not None:
            if not isinstance(self.budget_remaining_cents, int) or isinstance(self.budget_remaining_cents, bool):
                raise TypeError("Expected an integer for budget_remaining_cents")
            if self.budget_remaining_cents < -9223372036854775808:
                raise ValueError("budget_remaining_cents must be >= -9223372036854775808")
            if self.budget_remaining_cents > 9223372036854775807:
                raise ValueError("budget_remaining_cents must be <= 9223372036854775807")
        if not isinstance(self.requests_cap, Unset) and self.requests_cap is not None:
            if not isinstance(self.requests_cap, int) or isinstance(self.requests_cap, bool):
                raise TypeError("Expected an integer for requests_cap")
            if self.requests_cap < 0:
                raise ValueError("requests_cap must be >= 0")
            if self.requests_cap > 18446744073709551615:
                raise ValueError("requests_cap must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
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

        unit_caps = [unit_caps_item_data.to_dict() for unit_caps_item_data in self.unit_caps]

        units = [units_item_data.to_dict() for units_item_data in self.units]

        window = self.window

        if not isinstance(self.budget_cap, Unset) and self.budget_cap is not None:
            if not isinstance(self.budget_cap, int) or isinstance(self.budget_cap, bool):
                raise TypeError("Expected an integer for budget_cap")
            if self.budget_cap < -9223372036854775808:
                raise ValueError("budget_cap must be >= -9223372036854775808")
            if self.budget_cap > 9223372036854775807:
                raise ValueError("budget_cap must be <= 9223372036854775807")
        budget_cap: int | None | Unset
        if isinstance(self.budget_cap, Unset):
            budget_cap = UNSET
        else:
            budget_cap = self.budget_cap

        if not isinstance(self.budget_remaining_cents, Unset) and self.budget_remaining_cents is not None:
            if not isinstance(self.budget_remaining_cents, int) or isinstance(self.budget_remaining_cents, bool):
                raise TypeError("Expected an integer for budget_remaining_cents")
            if self.budget_remaining_cents < -9223372036854775808:
                raise ValueError("budget_remaining_cents must be >= -9223372036854775808")
            if self.budget_remaining_cents > 9223372036854775807:
                raise ValueError("budget_remaining_cents must be <= 9223372036854775807")
        budget_remaining_cents: int | None | Unset
        if isinstance(self.budget_remaining_cents, Unset):
            budget_remaining_cents = UNSET
        else:
            budget_remaining_cents = self.budget_remaining_cents

        member_set: None | str | Unset
        if isinstance(self.member_set, Unset):
            member_set = UNSET
        else:
            member_set = self.member_set

        if not isinstance(self.requests_cap, Unset) and self.requests_cap is not None:
            if not isinstance(self.requests_cap, int) or isinstance(self.requests_cap, bool):
                raise TypeError("Expected an integer for requests_cap")
            if self.requests_cap < 0:
                raise ValueError("requests_cap must be >= 0")
            if self.requests_cap > 18446744073709551615:
                raise ValueError("requests_cap must be <= 18446744073709551615")
        requests_cap: int | None | Unset
        if isinstance(self.requests_cap, Unset):
            requests_cap = UNSET
        else:
            requests_cap = self.requests_cap

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["requests"] = requests
        field_dict["spend_cents"] = spend_cents
        field_dict["unit_caps"] = unit_caps
        field_dict["units"] = units
        field_dict["window"] = window
        if not isinstance(budget_cap, Unset):
            field_dict["budget_cap"] = budget_cap
        if not isinstance(budget_remaining_cents, Unset):
            field_dict["budget_remaining_cents"] = budget_remaining_cents
        if not isinstance(member_set, Unset):
            field_dict["member_set"] = member_set
        if not isinstance(requests_cap, Unset):
            field_dict["requests_cap"] = requests_cap

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("GroupBucketUsageView.from_dict requires a mapping")
        d = dict(src_dict)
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

        _unit_caps = d.pop("unit_caps")
        if not isinstance(_unit_caps, list):
            raise TypeError("Expected a list for unit_caps")
        unit_caps = [UnitCapView.from_dict(unit_caps_item_data) for unit_caps_item_data in _unit_caps]

        _units = d.pop("units")
        if not isinstance(_units, list):
            raise TypeError("Expected a list for units")
        units = [UnitCountView.from_dict(units_item_data) for units_item_data in _units]

        window = d.pop("window")
        if not isinstance(window, str):
            raise TypeError("Expected a string for window")

        budget_cap = _parse_budget_cap(d.pop("budget_cap", UNSET))

        if not isinstance(budget_cap, Unset) and budget_cap is not None:
            if not isinstance(budget_cap, int) or isinstance(budget_cap, bool):
                raise TypeError("Expected an integer for budget_cap")
            if budget_cap < -9223372036854775808:
                raise ValueError("budget_cap must be >= -9223372036854775808")
            if budget_cap > 9223372036854775807:
                raise ValueError("budget_cap must be <= 9223372036854775807")

        budget_remaining_cents = _parse_budget_remaining_cents(d.pop("budget_remaining_cents", UNSET))

        if not isinstance(budget_remaining_cents, Unset) and budget_remaining_cents is not None:
            if not isinstance(budget_remaining_cents, int) or isinstance(budget_remaining_cents, bool):
                raise TypeError("Expected an integer for budget_remaining_cents")
            if budget_remaining_cents < -9223372036854775808:
                raise ValueError("budget_remaining_cents must be >= -9223372036854775808")
            if budget_remaining_cents > 9223372036854775807:
                raise ValueError("budget_remaining_cents must be <= 9223372036854775807")

        member_set = _parse_member_set(d.pop("member_set", UNSET))

        requests_cap = _parse_requests_cap(d.pop("requests_cap", UNSET))

        if not isinstance(requests_cap, Unset) and requests_cap is not None:
            if not isinstance(requests_cap, int) or isinstance(requests_cap, bool):
                raise TypeError("Expected an integer for requests_cap")
            if requests_cap < 0:
                raise ValueError("requests_cap must be >= 0")
            if requests_cap > 18446744073709551615:
                raise ValueError("requests_cap must be <= 18446744073709551615")

        if cls is GroupBucketUsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            group_bucket_usage_view = cls(
                requests,
                spend_cents,
                unit_caps,
                units,
                window,
                budget_cap,
                budget_remaining_cents,
                member_set,
                requests_cap,
            )
        else:
            group_bucket_usage_view = cls(
                requests=requests,
                spend_cents=spend_cents,
                unit_caps=unit_caps,
                units=units,
                window=window,
                budget_cap=budget_cap,
                budget_remaining_cents=budget_remaining_cents,
                member_set=member_set,
                requests_cap=requests_cap,
            )

        if d or cls is not GroupBucketUsageView:
            group_bucket_usage_view.additional_properties = d
        return group_bucket_usage_view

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
from ..models.unit_cap_view import UnitCapView
from ..models.unit_count_view import UnitCountView
