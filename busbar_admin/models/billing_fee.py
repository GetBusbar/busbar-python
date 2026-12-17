from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.billing_era import BillingEra


T = TypeVar("T", bound="BillingFee")


def _parse_lane(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for lane")
    return cast("None | str", data)


def _parse_priced_by(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for priced_by")
    return cast("None | str", data)


@_attrs_define(repr=False)
class BillingFee:
    """The single logical fee, whose ownership is independent of the delivered target.

    Attributes:
        era (BillingEra): Exact captured monetary era; an absent entry remains unknown.
        lane (None | str): Original fee lane; null means the flat fee base.
        priced_by (None | str): Historical entry used for the fee, null if no fee was priced.
        state (str): `not_owner`, `charged`, `refunded` or `unknown`.
    """

    era: BillingEra

    lane: None | str

    priced_by: None | str

    state: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        era = self.era.to_dict()

        lane: None | str
        lane = self.lane

        priced_by: None | str
        priced_by = self.priced_by

        state = self.state

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["era"] = era
        field_dict["lane"] = lane
        field_dict["priced_by"] = priced_by
        field_dict["state"] = state

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BillingFee.from_dict requires a mapping")
        d = dict(src_dict)
        era = BillingEra.from_dict(d.pop("era"))

        lane = _parse_lane(d.pop("lane"))

        priced_by = _parse_priced_by(d.pop("priced_by"))

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        if cls is BillingFee:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            billing_fee = cls(
                era,
                lane,
                priced_by,
                state,
            )
        else:
            billing_fee = cls(
                era=era,
                lane=lane,
                priced_by=priced_by,
                state=state,
            )

        if d or cls is not BillingFee:
            billing_fee.additional_properties = d
        return billing_fee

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
from ..models.billing_era import BillingEra
