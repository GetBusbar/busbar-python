from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType67")


@_attrs_define(repr=False)
class ConfigInputLimitType67:
    """
    Attributes:
        concurrent (int):
    """

    concurrent: int

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.concurrent, int) or isinstance(self.concurrent, bool):
            raise TypeError("Expected an integer for concurrent")
        if self.concurrent < 0:
            raise ValueError("concurrent must be >= 0")
        if self.concurrent > 18446744073709551615:
            raise ValueError("concurrent must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.concurrent, int) or isinstance(self.concurrent, bool):
            raise TypeError("Expected an integer for concurrent")
        if self.concurrent < 0:
            raise ValueError("concurrent must be >= 0")
        if self.concurrent > 18446744073709551615:
            raise ValueError("concurrent must be <= 18446744073709551615")
        concurrent = self.concurrent

        field_dict: dict[str, Any] = {
            "concurrent": concurrent,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType67.from_dict requires a mapping")
        d = dict(src_dict)
        concurrent = d.pop("concurrent")
        if not isinstance(concurrent, int) or isinstance(concurrent, bool):
            raise TypeError("Expected an integer for concurrent")
        if concurrent < 0:
            raise ValueError("concurrent must be >= 0")
        if concurrent > 18446744073709551615:
            raise ValueError("concurrent must be <= 18446744073709551615")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType67")
        config_input_limit_type_67 = cls(
            concurrent=concurrent,
        )

        return config_input_limit_type_67
