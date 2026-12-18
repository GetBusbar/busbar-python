from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="KeyRotationView")


def _parse_rotated_at(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for rotated_at")
    return cast("int | None", data)


@_attrs_define(repr=False)
class KeyRotationView:
    """`KeyView.rotation`: `generation` and `count` are decimal strings.

    Attributes:
        count (str):
        generation (str):
        rotated_at (int | None): Unix seconds of the last rotation; `null` until the key is first rotated.
    """

    count: str

    generation: str

    rotated_at: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.rotated_at is not None:
            if not isinstance(self.rotated_at, int) or isinstance(self.rotated_at, bool):
                raise TypeError("Expected an integer for rotated_at")
            if self.rotated_at < 0:
                raise ValueError("rotated_at must be >= 0")
            if self.rotated_at > 18446744073709551615:
                raise ValueError("rotated_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        generation = self.generation

        if self.rotated_at is not None:
            if not isinstance(self.rotated_at, int) or isinstance(self.rotated_at, bool):
                raise TypeError("Expected an integer for rotated_at")
            if self.rotated_at < 0:
                raise ValueError("rotated_at must be >= 0")
            if self.rotated_at > 18446744073709551615:
                raise ValueError("rotated_at must be <= 18446744073709551615")
        rotated_at: int | None
        rotated_at = self.rotated_at

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["count"] = count
        field_dict["generation"] = generation
        field_dict["rotated_at"] = rotated_at

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyRotationView.from_dict requires a mapping")
        d = dict(src_dict)
        count = d.pop("count")
        if not isinstance(count, str):
            raise TypeError("Expected a string for count")

        generation = d.pop("generation")
        if not isinstance(generation, str):
            raise TypeError("Expected a string for generation")

        rotated_at = _parse_rotated_at(d.pop("rotated_at"))

        if rotated_at is not None:
            if not isinstance(rotated_at, int) or isinstance(rotated_at, bool):
                raise TypeError("Expected an integer for rotated_at")
            if rotated_at < 0:
                raise ValueError("rotated_at must be >= 0")
            if rotated_at > 18446744073709551615:
                raise ValueError("rotated_at must be <= 18446744073709551615")

        if cls is KeyRotationView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_rotation_view = cls(
                count,
                generation,
                rotated_at,
            )
        else:
            key_rotation_view = cls(
                count=count,
                generation=generation,
                rotated_at=rotated_at,
            )

        if d or cls is not KeyRotationView:
            key_rotation_view.additional_properties = d
        return key_rotation_view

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
