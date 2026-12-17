from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.metric_sample_labels import MetricSampleLabels


T = TypeVar("T", bound="MetricSample")


def _parse_value(data: object) -> Decimal | float | int | None:
    if data is None:
        return data
    if not (isinstance(data, _JSON_NUMBER_TYPES) and not isinstance(data, bool)):
        raise TypeError("Invalid value for value")
    return cast("Decimal | float | int | None", data)


@_attrs_define(repr=False)
class MetricSample:
    """One series of a counter, gauge, summary or untyped family.

    Attributes:
        labels (MetricSampleLabels): The series' label pairs
        value (float | None): The recorded value; null when it is not a finite number
        name (str | Unset): Present when the series' name is not its family's (a summary's `_sum` and `_count`)
    """

    labels: MetricSampleLabels

    value: Decimal | float | int | None

    name: str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        labels = self.labels.to_dict()

        value: Decimal | float | int | None
        value = self.value

        name = self.name

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["labels"] = labels
        field_dict["value"] = value
        if not isinstance(name, Unset):
            field_dict["name"] = name

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MetricSample.from_dict requires a mapping")
        d = dict(src_dict)
        labels = MetricSampleLabels.from_dict(d.pop("labels"))

        value = _parse_value(d.pop("value"))

        name = d.pop("name", UNSET)
        if not isinstance(name, Unset) and (not isinstance(name, str)):
            raise TypeError("Expected a string for name")

        if cls is MetricSample:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            metric_sample = cls(
                labels,
                value,
                name,
            )
        else:
            metric_sample = cls(
                labels=labels,
                value=value,
                name=name,
            )

        if d or cls is not MetricSample:
            metric_sample.additional_properties = d
        return metric_sample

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
from ..models.metric_sample_labels import MetricSampleLabels
