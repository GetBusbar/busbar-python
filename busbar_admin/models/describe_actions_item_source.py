from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeActionsItemSource")


@_attrs_define(repr=False)
class DescribeActionsItemSource:
    """
    Attributes:
        authority (Literal['kind_root']):
        document (Literal['config']):
        pointer (str):
    """

    authority: Literal["kind_root"]

    document: Literal["config"]

    pointer: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authority = self.authority

        document = self.document

        pointer = self.pointer

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["authority"] = authority
        field_dict["document"] = document
        field_dict["pointer"] = pointer

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeActionsItemSource.from_dict requires a mapping")
        d = dict(src_dict)
        authority = cast("Literal['kind_root']", d.pop("authority"))
        if authority != "kind_root":
            raise ValueError("authority must match const 'kind_root'")

        document = cast("Literal['config']", d.pop("document"))
        if document != "config":
            raise ValueError("document must match const 'config'")

        pointer = d.pop("pointer")
        if not isinstance(pointer, str):
            raise TypeError("Expected a string for pointer")

        if cls is DescribeActionsItemSource:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_actions_item_source = cls(
                authority,
                document,
                pointer,
            )
        else:
            describe_actions_item_source = cls(
                authority=authority,
                document=document,
                pointer=pointer,
            )

        if d or cls is not DescribeActionsItemSource:
            describe_actions_item_source.additional_properties = d
        return describe_actions_item_source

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
