from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, to_standard_json

if TYPE_CHECKING:
    from ..models.metric_histogram_buckets_item import MetricHistogramBucketsItem
    from ..models.metric_histogram_labels import MetricHistogramLabels


T = TypeVar("T", bound="MetricHistogram")


def _parse_count(data: object) -> Decimal | float | int | None:
    if data is None:
        return data
    if not (isinstance(data, _JSON_NUMBER_TYPES) and not isinstance(data, bool)):
        raise TypeError("Invalid value for count")
    return cast("Decimal | float | int | None", data)


def _parse_sum_(data: object) -> Decimal | float | int | None:
    if data is None:
        return data
    if not (isinstance(data, _JSON_NUMBER_TYPES) and not isinstance(data, bool)):
        raise TypeError("Invalid value for sum_")
    return cast("Decimal | float | int | None", data)


@_attrs_define(repr=False)
class MetricHistogram:
    """One series of a histogram family: its cumulative buckets, then sum and count.

    Attributes:
        buckets (list[MetricHistogramBucketsItem]):
        count (float | None): The recorded value; null when it is not a finite number
        labels (MetricHistogramLabels): The series' label pairs
        sum_ (float | None): The recorded value; null when it is not a finite number
    """

    buckets: list[MetricHistogramBucketsItem]

    count: Decimal | float | int | None

    labels: MetricHistogramLabels

    sum_: Decimal | float | int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buckets = [buckets_item_data.to_dict() for buckets_item_data in self.buckets]

        count: Decimal | float | int | None
        count = self.count

        labels = self.labels.to_dict()

        sum_: Decimal | float | int | None
        sum_ = self.sum_

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["buckets"] = buckets
        field_dict["count"] = count
        field_dict["labels"] = labels
        field_dict["sum"] = sum_

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MetricHistogram.from_dict requires a mapping")
        d = dict(src_dict)
        _buckets = d.pop("buckets")
        if not isinstance(_buckets, list):
            raise TypeError("Expected a list for buckets")
        buckets = [MetricHistogramBucketsItem.from_dict(buckets_item_data) for buckets_item_data in _buckets]

        count = _parse_count(d.pop("count"))

        labels = MetricHistogramLabels.from_dict(d.pop("labels"))

        sum_ = _parse_sum_(d.pop("sum"))

        if cls is MetricHistogram:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            metric_histogram = cls(
                buckets,
                count,
                labels,
                sum_,
            )
        else:
            metric_histogram = cls(
                buckets=buckets,
                count=count,
                labels=labels,
                sum_=sum_,
            )

        if d or cls is not MetricHistogram:
            metric_histogram.additional_properties = d
        return metric_histogram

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
from ..models.metric_histogram_buckets_item import MetricHistogramBucketsItem
from ..models.metric_histogram_labels import MetricHistogramLabels
