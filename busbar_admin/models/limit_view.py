from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="LimitView")


def _parse_downgrade_to(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for downgrade_to")
    return cast("None | str | Unset", data)


def _parse_member_set(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for member_set")
    return cast("None | str | Unset", data)


def _parse_of(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for of")
    return cast("None | str | Unset", data)


def _parse_on_exhaust(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for on_exhaust")
    return cast("None | str | Unset", data)


def _parse_on_exhaustion(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for on_exhaustion")
    return cast("None | str | Unset", data)


def _parse_per(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for per")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class LimitView:
    """One limit inside a `GroupView`: an explicit metric, amount, window and scope projection of a
    config `LimitCfg`. The config file's compact `{ budget: 3000, per: month }` form is
    deserialize-only sugar; the read API projects it explicitly so a consumer never has to know
    the metric is the map key. `per` is `None` only for `concurrent` (an instantaneous gauge, no
    window); the scope is present only on a member-set-scoped limit.

        Attributes:
            amount (int): The cap amount (requests, the named unit's count, minor units of the cost unit for a money
                `budget`, whole units of `of` for a budget of a unit, or the in-flight gauge for
                `concurrent`).
            metric (str): `requests`, the name of a unit of the one list of units, `budget` or `concurrent`.
            downgrade_to (None | str | Unset): Where `on_exhaust: downgrade` sends exhausted traffic. Present iff
                downgrading.
            member_set (None | str | Unset): The member-set scope: present when the limit is scoped to one member set (it
                accounts and
                enforces only that set's traffic, per `(group, set)`); absent for a group-wide limit.
            of (None | str | Unset): The unit a `budget` counts, as the one list of units names it: present only beside
                `budget`, on a budget of a unit. Absent on a money budget and on every other metric.
            on_exhaust (None | str | Unset): The budget-exhaustion behavior: `block` or `downgrade`. Absent = block (the
                default).
            on_exhaustion (None | str | Unset): What this budget running dry does to a live session or stream unit: `finish`
                lets it
                finish. Absent = the unit is cut at the usage checkpoint (the default).
            per (None | str | Unset): The accounting window: `minute` | `hour` | `day` | `month` | `total`. Absent for
                `concurrent`.
    """

    amount: int

    metric: str

    downgrade_to: None | str | Unset = UNSET

    member_set: None | str | Unset = UNSET

    of: None | str | Unset = UNSET

    on_exhaust: None | str | Unset = UNSET

    on_exhaustion: None | str | Unset = UNSET

    per: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.amount, int) or isinstance(self.amount, bool):
            raise TypeError("Expected an integer for amount")
        if self.amount < 0:
            raise ValueError("amount must be >= 0")
        if self.amount > 18446744073709551615:
            raise ValueError("amount must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.amount, int) or isinstance(self.amount, bool):
            raise TypeError("Expected an integer for amount")
        if self.amount < 0:
            raise ValueError("amount must be >= 0")
        if self.amount > 18446744073709551615:
            raise ValueError("amount must be <= 18446744073709551615")
        amount = self.amount

        metric = self.metric

        downgrade_to: None | str | Unset
        if isinstance(self.downgrade_to, Unset):
            downgrade_to = UNSET
        else:
            downgrade_to = self.downgrade_to

        member_set: None | str | Unset
        if isinstance(self.member_set, Unset):
            member_set = UNSET
        else:
            member_set = self.member_set

        of: None | str | Unset
        if isinstance(self.of, Unset):
            of = UNSET
        else:
            of = self.of

        on_exhaust: None | str | Unset
        if isinstance(self.on_exhaust, Unset):
            on_exhaust = UNSET
        else:
            on_exhaust = self.on_exhaust

        on_exhaustion: None | str | Unset
        if isinstance(self.on_exhaustion, Unset):
            on_exhaustion = UNSET
        else:
            on_exhaustion = self.on_exhaustion

        per: None | str | Unset
        if isinstance(self.per, Unset):
            per = UNSET
        else:
            per = self.per

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["amount"] = amount
        field_dict["metric"] = metric
        if not isinstance(downgrade_to, Unset):
            field_dict["downgrade_to"] = downgrade_to
        if not isinstance(member_set, Unset):
            field_dict["member_set"] = member_set
        if not isinstance(of, Unset):
            field_dict["of"] = of
        if not isinstance(on_exhaust, Unset):
            field_dict["on_exhaust"] = on_exhaust
        if not isinstance(on_exhaustion, Unset):
            field_dict["on_exhaustion"] = on_exhaustion
        if not isinstance(per, Unset):
            field_dict["per"] = per

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LimitView.from_dict requires a mapping")
        d = dict(src_dict)
        amount = d.pop("amount")
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("Expected an integer for amount")
        if amount < 0:
            raise ValueError("amount must be >= 0")
        if amount > 18446744073709551615:
            raise ValueError("amount must be <= 18446744073709551615")

        metric = d.pop("metric")
        if not isinstance(metric, str):
            raise TypeError("Expected a string for metric")

        downgrade_to = _parse_downgrade_to(d.pop("downgrade_to", UNSET))

        member_set = _parse_member_set(d.pop("member_set", UNSET))

        of = _parse_of(d.pop("of", UNSET))

        on_exhaust = _parse_on_exhaust(d.pop("on_exhaust", UNSET))

        on_exhaustion = _parse_on_exhaustion(d.pop("on_exhaustion", UNSET))

        per = _parse_per(d.pop("per", UNSET))

        if cls is LimitView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            limit_view = cls(
                amount,
                metric,
                downgrade_to,
                member_set,
                of,
                on_exhaust,
                on_exhaustion,
                per,
            )
        else:
            limit_view = cls(
                amount=amount,
                metric=metric,
                downgrade_to=downgrade_to,
                member_set=member_set,
                of=of,
                on_exhaust=on_exhaust,
                on_exhaustion=on_exhaustion,
                per=per,
            )

        if d or cls is not LimitView:
            limit_view.additional_properties = d
        return limit_view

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
