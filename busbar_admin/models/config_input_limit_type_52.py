from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_52_per import ConfigInputLimitType52Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType52")


@_attrs_define(repr=False)
class ConfigInputLimitType52:
    """
    Attributes:
        per (ConfigInputLimitType52Per):
        tool_calls (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType52Per

    tool_calls: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.tool_calls, int) or isinstance(self.tool_calls, bool):
            raise TypeError("Expected an integer for tool_calls")
        if self.tool_calls < 0:
            raise ValueError("tool_calls must be >= 0")
        if self.tool_calls > 18446744073709551615:
            raise ValueError("tool_calls must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.tool_calls, int) or isinstance(self.tool_calls, bool):
            raise TypeError("Expected an integer for tool_calls")
        if self.tool_calls < 0:
            raise ValueError("tool_calls must be >= 0")
        if self.tool_calls > 18446744073709551615:
            raise ValueError("tool_calls must be <= 18446744073709551615")
        tool_calls = self.tool_calls

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "tool_calls": tool_calls,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType52.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType52Per(d.pop("per"))

        tool_calls = d.pop("tool_calls")
        if not isinstance(tool_calls, int) or isinstance(tool_calls, bool):
            raise TypeError("Expected an integer for tool_calls")
        if tool_calls < 0:
            raise ValueError("tool_calls must be >= 0")
        if tool_calls > 18446744073709551615:
            raise ValueError("tool_calls must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType52")
        if cls is ConfigInputLimitType52:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_52 = cls(
                per,
                tool_calls,
                pool,
            )
        else:
            config_input_limit_type_52 = cls(
                per=per,
                tool_calls=tool_calls,
                pool=pool,
            )

        return config_input_limit_type_52
