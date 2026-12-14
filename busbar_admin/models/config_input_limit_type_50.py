from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_50_per import ConfigInputLimitType50Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType50")


@_attrs_define(repr=False)
class ConfigInputLimitType50:
    """
    Attributes:
        interactions_priority_cache_read_tokens (int):
        per (ConfigInputLimitType50Per):
        pool (str | Unset):
    """

    interactions_priority_cache_read_tokens: int

    per: ConfigInputLimitType50Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        interactions_priority_cache_read_tokens = self.interactions_priority_cache_read_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "interactions_priority_cache_read_tokens": interactions_priority_cache_read_tokens,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType50.from_dict requires a mapping")
        d = dict(src_dict)
        interactions_priority_cache_read_tokens = d.pop("interactions_priority_cache_read_tokens")
        if not isinstance(interactions_priority_cache_read_tokens, int) or isinstance(
            interactions_priority_cache_read_tokens, bool
        ):
            raise TypeError("Expected an integer for interactions_priority_cache_read_tokens")

        per = ConfigInputLimitType50Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType50")
        if cls is ConfigInputLimitType50:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_50 = cls(
                interactions_priority_cache_read_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_50 = cls(
                interactions_priority_cache_read_tokens=interactions_priority_cache_read_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_50
