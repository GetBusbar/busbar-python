from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.observation_usage_view_counts import ObservationUsageViewCounts


T = TypeVar("T", bound="ObservationUsageView")


@_attrs_define(repr=False)
class ObservationUsageView:
    """An authoritative dated observation total. Decimal strings preserve exact numeric values
    in clients whose JSON number representation cannot represent every integer or decimal.

        Attributes:
            accounting_time (str): Original accounting time, as an exact epoch-seconds integer string.
            counts (ObservationUsageViewCounts): Disjoint raw class counts, as canonical decimal strings. No derived parents
                are inserted.
            destination (str):
            group (str):
            instance (str):
            key_id (str):
            rated_subject (str):
            serving_subject (str):
            spend_micros (str): Committed spend in micro-units (1e-6 of the cost unit), as an exact decimal string (up to
                three fractional places: whole nano-units). Never repriced.
    """

    accounting_time: str

    counts: ObservationUsageViewCounts

    destination: str

    group: str

    instance: str

    key_id: str

    rated_subject: str

    serving_subject: str

    spend_micros: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accounting_time = self.accounting_time

        counts = self.counts.to_dict()

        destination = self.destination

        group = self.group

        instance = self.instance

        key_id = self.key_id

        rated_subject = self.rated_subject

        serving_subject = self.serving_subject

        spend_micros = self.spend_micros

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["accounting_time"] = accounting_time
        field_dict["counts"] = counts
        field_dict["destination"] = destination
        field_dict["group"] = group
        field_dict["instance"] = instance
        field_dict["key_id"] = key_id
        field_dict["rated_subject"] = rated_subject
        field_dict["serving_subject"] = serving_subject
        field_dict["spend_micros"] = spend_micros

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ObservationUsageView.from_dict requires a mapping")
        d = dict(src_dict)
        accounting_time = d.pop("accounting_time")
        if not isinstance(accounting_time, str):
            raise TypeError("Expected a string for accounting_time")

        counts = ObservationUsageViewCounts.from_dict(d.pop("counts"))

        destination = d.pop("destination")
        if not isinstance(destination, str):
            raise TypeError("Expected a string for destination")

        group = d.pop("group")
        if not isinstance(group, str):
            raise TypeError("Expected a string for group")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        key_id = d.pop("key_id")
        if not isinstance(key_id, str):
            raise TypeError("Expected a string for key_id")

        rated_subject = d.pop("rated_subject")
        if not isinstance(rated_subject, str):
            raise TypeError("Expected a string for rated_subject")

        serving_subject = d.pop("serving_subject")
        if not isinstance(serving_subject, str):
            raise TypeError("Expected a string for serving_subject")

        spend_micros = d.pop("spend_micros")
        if not isinstance(spend_micros, str):
            raise TypeError("Expected a string for spend_micros")

        if cls is ObservationUsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            observation_usage_view = cls(
                accounting_time,
                counts,
                destination,
                group,
                instance,
                key_id,
                rated_subject,
                serving_subject,
                spend_micros,
            )
        else:
            observation_usage_view = cls(
                accounting_time=accounting_time,
                counts=counts,
                destination=destination,
                group=group,
                instance=instance,
                key_id=key_id,
                rated_subject=rated_subject,
                serving_subject=serving_subject,
                spend_micros=spend_micros,
            )

        if d or cls is not ObservationUsageView:
            observation_usage_view.additional_properties = d
        return observation_usage_view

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
from ..models.observation_usage_view_counts import ObservationUsageViewCounts
