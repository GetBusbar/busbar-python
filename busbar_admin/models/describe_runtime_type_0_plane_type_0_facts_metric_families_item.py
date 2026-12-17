from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem:
    """
    Attributes:
        kind (str):
        label_keys (list[str]):
        name (str):
    """

    kind: str

    label_keys: list[str]

    name: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        label_keys = self.label_keys

        name = self.name

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["kind"] = kind
        field_dict["label_keys"] = label_keys
        field_dict["name"] = name

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem.from_dict requires a mapping")
        d = dict(src_dict)
        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        _label_keys = d.pop("label_keys")
        if not isinstance(_label_keys, list):
            raise TypeError("Expected a list for label_keys")
        if not all(isinstance(item, str) for item in _label_keys):
            raise TypeError("Invalid list element for label_keys")
        label_keys = cast("list[str]", _label_keys)

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        if cls is DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0_facts_metric_families_item = cls(
                kind,
                label_keys,
                name,
            )
        else:
            describe_runtime_type_0_plane_type_0_facts_metric_families_item = cls(
                kind=kind,
                label_keys=label_keys,
                name=name,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem:
            describe_runtime_type_0_plane_type_0_facts_metric_families_item.additional_properties = d
        return describe_runtime_type_0_plane_type_0_facts_metric_families_item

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
