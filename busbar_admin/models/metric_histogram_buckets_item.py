from __future__ import annotations

from collections.abc import Mapping
from decimal import Decimal
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import _JSON_NUMBER_TYPES, to_standard_json

T = TypeVar("T", bound="MetricHistogramBucketsItem")


def _parse_count(data: object) -> Decimal | float | int | None:
    if data is None:
        return data
    if not (isinstance(data, _JSON_NUMBER_TYPES) and not isinstance(data, bool)):
        raise TypeError("Invalid value for count")
    return cast("Decimal | float | int | None", data)


@_attrs_define(repr=False)
class MetricHistogramBucketsItem:
    """
    Attributes:
        count (float | None): The recorded value; null when it is not a finite number
        le (str):
    """

    count: Decimal | float | int | None

    le: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count: Decimal | float | int | None
        count = self.count

        le = self.le

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["count"] = count
        field_dict["le"] = le

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MetricHistogramBucketsItem.from_dict requires a mapping")
        d = dict(src_dict)

        count = _parse_count(d.pop("count"))

        le = d.pop("le")
        if not isinstance(le, str):
            raise TypeError("Expected a string for le")

        if cls is MetricHistogramBucketsItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            metric_histogram_buckets_item = cls(
                count,
                le,
            )
        else:
            metric_histogram_buckets_item = cls(
                count=count,
                le=le,
            )

        if d or cls is not MetricHistogramBucketsItem:
            metric_histogram_buckets_item.additional_properties = d
        return metric_histogram_buckets_item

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
