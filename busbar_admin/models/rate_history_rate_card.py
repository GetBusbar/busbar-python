from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.rate_history_measurement import RateHistoryMeasurement
    from ..models.rate_history_plane_fees import RateHistoryPlaneFees
    from ..models.rate_history_plane_rate_card import RateHistoryPlaneRateCard


T = TypeVar("T", bound="RateHistoryRateCard")


@_attrs_define(repr=False)
class RateHistoryRateCard:
    """A whole rate card, as the entry stores it. Every money figure is an exact decimal string.

    Attributes:
        cards (list[RateHistoryPlaneRateCard]): Every rate card the entry holds: the flat rate card (`plane` null) when
            one is configured,
            then each other plane's own rate card. A plane with no rate card here is not priced by
            this entry; a rate card here that names no lane refuses to price that lane.
        measurements (list[RateHistoryMeasurement]): Plugin measurement rates, by plugin kind and configured namespace.
        per_request_fee_minor (str): The flat per-request fee, in minor units (hundredths of the cost unit the rate card
            is
            priced in), as decimal text.
        plane_fees (list[RateHistoryPlaneFees]): Each other plane's own fees.
    """

    cards: list[RateHistoryPlaneRateCard]

    measurements: list[RateHistoryMeasurement]

    per_request_fee_minor: str

    plane_fees: list[RateHistoryPlaneFees]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cards = [cards_item_data.to_dict() for cards_item_data in self.cards]

        measurements = [measurements_item_data.to_dict() for measurements_item_data in self.measurements]

        per_request_fee_minor = self.per_request_fee_minor

        plane_fees = [plane_fees_item_data.to_dict() for plane_fees_item_data in self.plane_fees]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["cards"] = cards
        field_dict["measurements"] = measurements
        field_dict["per_request_fee_minor"] = per_request_fee_minor
        field_dict["plane_fees"] = plane_fees

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryRateCard.from_dict requires a mapping")
        d = dict(src_dict)
        _cards = d.pop("cards")
        if not isinstance(_cards, list):
            raise TypeError("Expected a list for cards")
        cards = [RateHistoryPlaneRateCard.from_dict(cards_item_data) for cards_item_data in _cards]

        _measurements = d.pop("measurements")
        if not isinstance(_measurements, list):
            raise TypeError("Expected a list for measurements")
        measurements = [
            RateHistoryMeasurement.from_dict(measurements_item_data) for measurements_item_data in _measurements
        ]

        per_request_fee_minor = d.pop("per_request_fee_minor")
        if not isinstance(per_request_fee_minor, str):
            raise TypeError("Expected a string for per_request_fee_minor")

        _plane_fees = d.pop("plane_fees")
        if not isinstance(_plane_fees, list):
            raise TypeError("Expected a list for plane_fees")
        plane_fees = [RateHistoryPlaneFees.from_dict(plane_fees_item_data) for plane_fees_item_data in _plane_fees]

        if cls is RateHistoryRateCard:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_rate_card = cls(
                cards,
                measurements,
                per_request_fee_minor,
                plane_fees,
            )
        else:
            rate_history_rate_card = cls(
                cards=cards,
                measurements=measurements,
                per_request_fee_minor=per_request_fee_minor,
                plane_fees=plane_fees,
            )

        if d or cls is not RateHistoryRateCard:
            rate_history_rate_card.additional_properties = d
        return rate_history_rate_card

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
from ..models.rate_history_measurement import RateHistoryMeasurement
from ..models.rate_history_plane_fees import RateHistoryPlaneFees
from ..models.rate_history_plane_rate_card import RateHistoryPlaneRateCard
