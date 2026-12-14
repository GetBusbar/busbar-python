from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_46_per import ConfigInputLimitType46Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType46")


@_attrs_define(repr=False)
class ConfigInputLimitType46:
    """
    Attributes:
        interactions_flex_output_tokens (int):
        per (ConfigInputLimitType46Per):
        pool (str | Unset):
    """

    interactions_flex_output_tokens: int

    per: ConfigInputLimitType46Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        interactions_flex_output_tokens = self.interactions_flex_output_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "interactions_flex_output_tokens": interactions_flex_output_tokens,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType46.from_dict requires a mapping")
        d = dict(src_dict)
        interactions_flex_output_tokens = d.pop("interactions_flex_output_tokens")
        if not isinstance(interactions_flex_output_tokens, int) or isinstance(interactions_flex_output_tokens, bool):
            raise TypeError("Expected an integer for interactions_flex_output_tokens")

        per = ConfigInputLimitType46Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType46")
        if cls is ConfigInputLimitType46:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_46 = cls(
                interactions_flex_output_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_46 = cls(
                interactions_flex_output_tokens=interactions_flex_output_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_46
