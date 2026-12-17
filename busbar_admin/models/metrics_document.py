from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.metric_family import MetricFamily


T = TypeVar("T", bound="MetricsDocument")


def _parse_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for cursor")
    return cast("None | str", data)


@_attrs_define(repr=False)
class MetricsDocument:
    """`GET /metrics` and `GET /metrics/hooks` as JSON: every family in one answer.

    Attributes:
        cursor (None | str): Always null: every series is in the one answer
        families (list[MetricFamily]):
    """

    cursor: None | str

    families: list[MetricFamily]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cursor: None | str
        cursor = self.cursor

        families = [families_item_data.to_dict() for families_item_data in self.families]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["cursor"] = cursor
        field_dict["families"] = families

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MetricsDocument.from_dict requires a mapping")
        d = dict(src_dict)

        cursor = _parse_cursor(d.pop("cursor"))

        _families = d.pop("families")
        if not isinstance(_families, list):
            raise TypeError("Expected a list for families")
        families = [MetricFamily.from_dict(families_item_data) for families_item_data in _families]

        if cls is MetricsDocument:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            metrics_document = cls(
                cursor,
                families,
            )
        else:
            metrics_document = cls(
                cursor=cursor,
                families=families,
            )

        if d or cls is not MetricsDocument:
            metrics_document.additional_properties = d
        return metrics_document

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
from ..models.metric_family import MetricFamily
