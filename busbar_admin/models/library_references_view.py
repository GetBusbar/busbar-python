from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LibraryReferencesView")


@_attrs_define(repr=False)
class LibraryReferencesView:
    """The registrations naming a library entry: how many, and their paths under the owning plane's
    config block.

        Attributes:
            count (int):
            paths (list[str]):
    """

    count: int

    paths: list[str]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.count, int) or isinstance(self.count, bool):
            raise TypeError("Expected an integer for count")
        if self.count < 0:
            raise ValueError("count must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.count, int) or isinstance(self.count, bool):
            raise TypeError("Expected an integer for count")
        if self.count < 0:
            raise ValueError("count must be >= 0")
        count = self.count

        paths = self.paths

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["count"] = count
        field_dict["paths"] = paths

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LibraryReferencesView.from_dict requires a mapping")
        d = dict(src_dict)
        count = d.pop("count")
        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Expected an integer for count")
        if count < 0:
            raise ValueError("count must be >= 0")

        _paths = d.pop("paths")
        if not isinstance(_paths, list):
            raise TypeError("Expected a list for paths")
        if not all(isinstance(item, str) for item in _paths):
            raise TypeError("Invalid list element for paths")
        paths = cast("list[str]", _paths)

        if cls is LibraryReferencesView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            library_references_view = cls(
                count,
                paths,
            )
        else:
            library_references_view = cls(
                count=count,
                paths=paths,
            )

        if d or cls is not LibraryReferencesView:
            library_references_view.additional_properties = d
        return library_references_view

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
