from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CacheFlushView")


@_attrs_define(repr=False)
class CacheFlushView:
    """`POST /auth/cache/flush`: number of cached credential-decision entries dropped.

    Attributes:
        flushed (int):
    """

    flushed: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.flushed, int) or isinstance(self.flushed, bool):
            raise TypeError("Expected an integer for flushed")
        if self.flushed < 0:
            raise ValueError("flushed must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.flushed, int) or isinstance(self.flushed, bool):
            raise TypeError("Expected an integer for flushed")
        if self.flushed < 0:
            raise ValueError("flushed must be >= 0")
        flushed = self.flushed

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["flushed"] = flushed

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CacheFlushView.from_dict requires a mapping")
        d = dict(src_dict)
        flushed = d.pop("flushed")
        if not isinstance(flushed, int) or isinstance(flushed, bool):
            raise TypeError("Expected an integer for flushed")
        if flushed < 0:
            raise ValueError("flushed must be >= 0")

        cache_flush_view = cls(
            flushed=flushed,
        )

        if d or cls is not CacheFlushView:
            cache_flush_view.additional_properties = d
        return cache_flush_view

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
