from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.billing_quantity import BillingQuantity


T = TypeVar("T", bound="BillingClass")


def _parse_billed(data: object) -> BillingQuantity | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "count" in data and "source" in data:
            billed_type_0 = BillingQuantity.from_dict(data)

            return billed_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for billed") from _last_err
    raise ValueError("Invalid value for billed")


def _parse_estimated(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for estimated")
    return cast("None | str", data)


def _parse_floor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for floor")
    return cast("None | str", data)


def _parse_reported(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reported")
    return cast("None | str", data)


def _parse_selected(data: object) -> BillingQuantity | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "count" in data and "source" in data:
            selected_type_0 = BillingQuantity.from_dict(data)

            return selected_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for selected") from _last_err
    raise ValueError("Invalid value for selected")


@_attrs_define(repr=False)
class BillingClass:
    """All signed raw and derived quantities for one declared class.

    Attributes:
        billed (BillingQuantity | None): Producer's eligible bill; never an estimate.
        estimated (None | str): Estimate, null when unknown.
        floor (None | str): Observed lower bound, null when unknown.
        rate_high_water (str): Independent physical high-water quantity.
        reported (None | str): Reported quantity, null when unknown.
        selected (BillingQuantity | None): Producer's source selection.
    """

    billed: BillingQuantity | None

    estimated: None | str

    floor: None | str

    rate_high_water: str

    reported: None | str

    selected: BillingQuantity | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billed: dict[str, Any] | None
        if isinstance(self.billed, BillingQuantity):
            billed = self.billed.to_dict()
        else:
            billed = self.billed

        estimated: None | str
        estimated = self.estimated

        floor: None | str
        floor = self.floor

        rate_high_water = self.rate_high_water

        reported: None | str
        reported = self.reported

        selected: dict[str, Any] | None
        if isinstance(self.selected, BillingQuantity):
            selected = self.selected.to_dict()
        else:
            selected = self.selected

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["billed"] = billed
        field_dict["estimated"] = estimated
        field_dict["floor"] = floor
        field_dict["rate_high_water"] = rate_high_water
        field_dict["reported"] = reported
        field_dict["selected"] = selected

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BillingClass.from_dict requires a mapping")
        d = dict(src_dict)

        billed = _parse_billed(d.pop("billed"))

        estimated = _parse_estimated(d.pop("estimated"))

        floor = _parse_floor(d.pop("floor"))

        rate_high_water = d.pop("rate_high_water")
        if not isinstance(rate_high_water, str):
            raise TypeError("Expected a string for rate_high_water")

        reported = _parse_reported(d.pop("reported"))

        selected = _parse_selected(d.pop("selected"))

        if cls is BillingClass:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            billing_class = cls(
                billed,
                estimated,
                floor,
                rate_high_water,
                reported,
                selected,
            )
        else:
            billing_class = cls(
                billed=billed,
                estimated=estimated,
                floor=floor,
                rate_high_water=rate_high_water,
                reported=reported,
                selected=selected,
            )

        if d or cls is not BillingClass:
            billing_class.additional_properties = d
        return billing_class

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
from ..models.billing_quantity import BillingQuantity
