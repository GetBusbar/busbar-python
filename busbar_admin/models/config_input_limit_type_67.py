from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConfigInputLimitType67")


@_attrs_define(repr=False)
class ConfigInputLimitType67:
    """
    Attributes:
        concurrent (int):
    """

    concurrent: int

    def to_dict(self) -> dict[str, Any]:
        concurrent = self.concurrent

        field_dict: dict[str, Any] = {
            "concurrent": concurrent,
        }

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType67.from_dict requires a mapping")
        d = dict(src_dict)
        concurrent = d.pop("concurrent")
        if not isinstance(concurrent, int) or isinstance(concurrent, bool):
            raise TypeError("Expected an integer for concurrent")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType67")
        config_input_limit_type_67 = cls(
            concurrent=concurrent,
        )

        return config_input_limit_type_67
