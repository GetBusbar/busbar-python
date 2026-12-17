from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeManagement")


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


@_attrs_define(repr=False)
class DescribeManagement:
    """Availability describes a source mapping, not permission or guaranteed writability. Lifecycle schema is not the
    complete raw authoring grammar; source/precedence is revalidated at commit.

        Attributes:
            available (bool):
            plugin_schema_scope (Literal['lifecycle_settings']):
            reason (None | str):
    """

    available: bool

    plugin_schema_scope: Literal["lifecycle_settings"]

    reason: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        plugin_schema_scope = self.plugin_schema_scope

        reason: None | str
        reason = self.reason

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["available"] = available
        field_dict["plugin_schema_scope"] = plugin_schema_scope
        field_dict["reason"] = reason

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeManagement.from_dict requires a mapping")
        d = dict(src_dict)
        available = d.pop("available")
        if not isinstance(available, bool):
            raise TypeError("Expected a boolean for available")

        plugin_schema_scope = cast("Literal['lifecycle_settings']", d.pop("plugin_schema_scope"))
        if plugin_schema_scope != "lifecycle_settings":
            raise ValueError("plugin_schema_scope must match const 'lifecycle_settings'")

        reason = _parse_reason(d.pop("reason"))

        if cls is DescribeManagement:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_management = cls(
                available,
                plugin_schema_scope,
                reason,
            )
        else:
            describe_management = cls(
                available=available,
                plugin_schema_scope=plugin_schema_scope,
                reason=reason,
            )

        if d or cls is not DescribeManagement:
            describe_management.additional_properties = d
        return describe_management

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
