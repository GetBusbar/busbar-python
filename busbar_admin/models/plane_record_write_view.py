from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="PlaneRecordWriteView")


def _parse_parent(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for parent")
    return cast("None | str", data)


@_attrs_define(repr=False)
class PlaneRecordWriteView:
    """`POST /plane-record-write`'s answer: what was written, and when.

    Attributes:
        id (str):
        kind (str):
        parent (None | str):
        plane (str):
        terminal (bool):
        written_at (int): The arrival second the record was written at.
    """

    id: str

    kind: str

    parent: None | str

    plane: str

    terminal: bool

    written_at: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.written_at, int) or isinstance(self.written_at, bool):
            raise TypeError("Expected an integer for written_at")
        if self.written_at < 0:
            raise ValueError("written_at must be >= 0")
        if self.written_at > 18446744073709551615:
            raise ValueError("written_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        parent: None | str
        parent = self.parent

        plane = self.plane

        terminal = self.terminal

        if not isinstance(self.written_at, int) or isinstance(self.written_at, bool):
            raise TypeError("Expected an integer for written_at")
        if self.written_at < 0:
            raise ValueError("written_at must be >= 0")
        if self.written_at > 18446744073709551615:
            raise ValueError("written_at must be <= 18446744073709551615")
        written_at = self.written_at

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["id"] = id
        field_dict["kind"] = kind
        field_dict["parent"] = parent
        field_dict["plane"] = plane
        field_dict["terminal"] = terminal
        field_dict["written_at"] = written_at

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PlaneRecordWriteView.from_dict requires a mapping")
        d = dict(src_dict)
        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        parent = _parse_parent(d.pop("parent"))

        plane = d.pop("plane")
        if not isinstance(plane, str):
            raise TypeError("Expected a string for plane")

        terminal = d.pop("terminal")
        if not isinstance(terminal, bool):
            raise TypeError("Expected a boolean for terminal")

        written_at = d.pop("written_at")
        if not isinstance(written_at, int) or isinstance(written_at, bool):
            raise TypeError("Expected an integer for written_at")
        if written_at < 0:
            raise ValueError("written_at must be >= 0")
        if written_at > 18446744073709551615:
            raise ValueError("written_at must be <= 18446744073709551615")

        if cls is PlaneRecordWriteView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plane_record_write_view = cls(
                id,
                kind,
                parent,
                plane,
                terminal,
                written_at,
            )
        else:
            plane_record_write_view = cls(
                id=id,
                kind=kind,
                parent=parent,
                plane=plane,
                terminal=terminal,
                written_at=written_at,
            )

        if d or cls is not PlaneRecordWriteView:
            plane_record_write_view.additional_properties = d
        return plane_record_write_view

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
