from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.metric_histogram import MetricHistogram
    from ..models.metric_sample import MetricSample


T = TypeVar("T", bound="MetricFamily")


def _parse_series_item(data: object) -> MetricHistogram | MetricSample:
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "labels" in data and "value" in data:
            series_item_type_0 = MetricSample.from_dict(data)

            return series_item_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "labels" in data and "buckets" in data and "sum" in data and "count" in data:
            series_item_type_1 = MetricHistogram.from_dict(data)

            return series_item_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for series_item") from _last_err
    raise ValueError("Invalid value for series_item")


@_attrs_define(repr=False)
class MetricFamily:
    """
    Attributes:
        help_ (str):
        labels (list[str]): The label names its series use, in first-seen order (`le` is a histogram bucket coordinate,
            not a label)
        name (str):
        owner (str): `core` for core's own `busbar_*` families; `plugin` for what reached the registry from a plugin
        series (list[MetricHistogram | MetricSample]):
        type_ (str):
    """

    help_: str

    labels: list[str]

    name: str

    owner: str

    series: list[MetricHistogram | MetricSample]

    type_: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        help_ = self.help_

        labels = self.labels

        name = self.name

        owner = self.owner

        series = []
        for series_item_data in self.series:
            series_item: dict[str, Any]
            if isinstance(series_item_data, MetricSample):
                series_item = series_item_data.to_dict()
            else:
                series_item = series_item_data.to_dict()

            series.append(series_item)

        type_ = self.type_

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["help"] = help_
        field_dict["labels"] = labels
        field_dict["name"] = name
        field_dict["owner"] = owner
        field_dict["series"] = series
        field_dict["type"] = type_

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MetricFamily.from_dict requires a mapping")
        d = dict(src_dict)
        help_ = d.pop("help")
        if not isinstance(help_, str):
            raise TypeError("Expected a string for help")

        _labels = d.pop("labels")
        if not isinstance(_labels, list):
            raise TypeError("Expected a list for labels")
        if not all(isinstance(item, str) for item in _labels):
            raise TypeError("Invalid list element for labels")
        labels = cast("list[str]", _labels)

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        owner = d.pop("owner")
        if not isinstance(owner, str):
            raise TypeError("Expected a string for owner")

        _series = d.pop("series")
        if not isinstance(_series, list):
            raise TypeError("Expected a list for series")
        series = []
        for series_item_data in _series:
            series_item = _parse_series_item(series_item_data)

            series.append(series_item)

        type_ = d.pop("type")
        if not isinstance(type_, str):
            raise TypeError("Expected a string for type")

        if cls is MetricFamily:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            metric_family = cls(
                help_,
                labels,
                name,
                owner,
                series,
                type_,
            )
        else:
            metric_family = cls(
                help_=help_,
                labels=labels,
                name=name,
                owner=owner,
                series=series,
                type_=type_,
            )

        if d or cls is not MetricFamily:
            metric_family.additional_properties = d
        return metric_family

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
from ..models.metric_histogram import MetricHistogram
from ..models.metric_sample import MetricSample
