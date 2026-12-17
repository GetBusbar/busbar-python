from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_44_per import ConfigInputLimitType44Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType44")


@_attrs_define(repr=False)
class ConfigInputLimitType44:
    """
    Attributes:
        per (ConfigInputLimitType44Per):
        tool_use_prompt_tokens (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType44Per

    tool_use_prompt_tokens: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.tool_use_prompt_tokens, int) or isinstance(self.tool_use_prompt_tokens, bool):
            raise TypeError("Expected an integer for tool_use_prompt_tokens")
        if self.tool_use_prompt_tokens < 0:
            raise ValueError("tool_use_prompt_tokens must be >= 0")
        if self.tool_use_prompt_tokens > 18446744073709551615:
            raise ValueError("tool_use_prompt_tokens must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.tool_use_prompt_tokens, int) or isinstance(self.tool_use_prompt_tokens, bool):
            raise TypeError("Expected an integer for tool_use_prompt_tokens")
        if self.tool_use_prompt_tokens < 0:
            raise ValueError("tool_use_prompt_tokens must be >= 0")
        if self.tool_use_prompt_tokens > 18446744073709551615:
            raise ValueError("tool_use_prompt_tokens must be <= 18446744073709551615")
        tool_use_prompt_tokens = self.tool_use_prompt_tokens

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "tool_use_prompt_tokens": tool_use_prompt_tokens,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType44.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType44Per(d.pop("per"))

        tool_use_prompt_tokens = d.pop("tool_use_prompt_tokens")
        if not isinstance(tool_use_prompt_tokens, int) or isinstance(tool_use_prompt_tokens, bool):
            raise TypeError("Expected an integer for tool_use_prompt_tokens")
        if tool_use_prompt_tokens < 0:
            raise ValueError("tool_use_prompt_tokens must be >= 0")
        if tool_use_prompt_tokens > 18446744073709551615:
            raise ValueError("tool_use_prompt_tokens must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType44")
        if cls is ConfigInputLimitType44:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_44 = cls(
                per,
                tool_use_prompt_tokens,
                pool,
            )
        else:
            config_input_limit_type_44 = cls(
                per=per,
                tool_use_prompt_tokens=tool_use_prompt_tokens,
                pool=pool,
            )

        return config_input_limit_type_44
