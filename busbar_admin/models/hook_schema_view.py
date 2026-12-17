from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="HookSchemaView")


@_attrs_define(repr=False)
class HookSchemaView:
    """`GET /hooks/{name}/schema` returns the settings JSON Schema from the configured hook's plugin
    registry entry. The schema is null when no usable declaration is available.

        Attributes:
            name (str):
            schema (Any): The settings JSON Schema as stored in the registry, or null.
    """

    name: str

    schema: Any

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["name"] = name
        field_dict["schema"] = schema

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookSchemaView.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        schema = d.pop("schema")

        if cls is HookSchemaView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_schema_view = cls(
                name,
                schema,
            )
        else:
            hook_schema_view = cls(
                name=name,
                schema=schema,
            )

        if d or cls is not HookSchemaView:
            hook_schema_view.additional_properties = d
        return hook_schema_view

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
