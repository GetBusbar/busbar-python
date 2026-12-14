from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_4_per import ConfigInputLimitType4Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType4")


@_attrs_define(repr=False)
class ConfigInputLimitType4:
    """
    Attributes:
        input_tokens (int):
        per (ConfigInputLimitType4Per):
        pool (str | Unset):
    """

    input_tokens: int

    per: ConfigInputLimitType4Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        input_tokens = self.input_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "input_tokens": input_tokens,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType4.from_dict requires a mapping")
        d = dict(src_dict)
        input_tokens = d.pop("input_tokens")
        if not isinstance(input_tokens, int) or isinstance(input_tokens, bool):
            raise TypeError("Expected an integer for input_tokens")

        per = ConfigInputLimitType4Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType4")
        if cls is ConfigInputLimitType4:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_4 = cls(
                input_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_4 = cls(
                input_tokens=input_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_4
