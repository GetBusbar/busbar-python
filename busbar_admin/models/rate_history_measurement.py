from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.rate_history_rate import RateHistoryRate


T = TypeVar("T", bound="RateHistoryMeasurement")


@_attrs_define(repr=False)
class RateHistoryMeasurement:
    """One plugin measurement namespace's rates.

    Attributes:
        kind (str): The plugin kind.
        namespace (str): The configured namespace.
        rate_card_lane (str): The measurement lane as the whole rate card keys it.
        rates (list[RateHistoryRate]): Every class the namespace prices.
    """

    kind: str

    namespace: str

    rate_card_lane: str

    rates: list[RateHistoryRate]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        namespace = self.namespace

        rate_card_lane = self.rate_card_lane

        rates = [rates_item_data.to_dict() for rates_item_data in self.rates]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["kind"] = kind
        field_dict["namespace"] = namespace
        field_dict["rate_card_lane"] = rate_card_lane
        field_dict["rates"] = rates

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryMeasurement.from_dict requires a mapping")
        d = dict(src_dict)
        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        namespace = d.pop("namespace")
        if not isinstance(namespace, str):
            raise TypeError("Expected a string for namespace")

        rate_card_lane = d.pop("rate_card_lane")
        if not isinstance(rate_card_lane, str):
            raise TypeError("Expected a string for rate_card_lane")

        _rates = d.pop("rates")
        if not isinstance(_rates, list):
            raise TypeError("Expected a list for rates")
        rates = [RateHistoryRate.from_dict(rates_item_data) for rates_item_data in _rates]

        if cls is RateHistoryMeasurement:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_measurement = cls(
                kind,
                namespace,
                rate_card_lane,
                rates,
            )
        else:
            rate_history_measurement = cls(
                kind=kind,
                namespace=namespace,
                rate_card_lane=rate_card_lane,
                rates=rates,
            )

        if d or cls is not RateHistoryMeasurement:
            rate_history_measurement.additional_properties = d
        return rate_history_measurement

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
from ..models.rate_history_rate import RateHistoryRate
