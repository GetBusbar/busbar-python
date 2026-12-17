from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_47_per import ConfigInputLimitType47Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType47")


@_attrs_define(repr=False)
class ConfigInputLimitType47:
    """
    Attributes:
        interactions_flex_cache_read_tokens (int):
        per (ConfigInputLimitType47Per):
        pool (str | Unset):
    """

    interactions_flex_cache_read_tokens: int

    per: ConfigInputLimitType47Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if isinstance(self.interactions_flex_cache_read_tokens, int) and not isinstance(
            self.interactions_flex_cache_read_tokens, bool
        ):
            if self.interactions_flex_cache_read_tokens < 0:
                raise ValueError("interactions_flex_cache_read_tokens must be >= 0")
            if self.interactions_flex_cache_read_tokens > 18446744073709551615:
                raise ValueError("interactions_flex_cache_read_tokens must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.interactions_flex_cache_read_tokens, int) and not isinstance(
            self.interactions_flex_cache_read_tokens, bool
        ):
            if self.interactions_flex_cache_read_tokens < 0:
                raise ValueError("interactions_flex_cache_read_tokens must be >= 0")
            if self.interactions_flex_cache_read_tokens > 18446744073709551615:
                raise ValueError("interactions_flex_cache_read_tokens must be <= 18446744073709551615")
        interactions_flex_cache_read_tokens = self.interactions_flex_cache_read_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "interactions_flex_cache_read_tokens": interactions_flex_cache_read_tokens,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType47.from_dict requires a mapping")
        d = dict(src_dict)
        interactions_flex_cache_read_tokens = d.pop("interactions_flex_cache_read_tokens")
        if not isinstance(interactions_flex_cache_read_tokens, int) or isinstance(
            interactions_flex_cache_read_tokens, bool
        ):
            raise TypeError("Expected an integer for interactions_flex_cache_read_tokens")
        if isinstance(interactions_flex_cache_read_tokens, int) and not isinstance(
            interactions_flex_cache_read_tokens, bool
        ):
            if interactions_flex_cache_read_tokens < 0:
                raise ValueError("interactions_flex_cache_read_tokens must be >= 0")
            if interactions_flex_cache_read_tokens > 18446744073709551615:
                raise ValueError("interactions_flex_cache_read_tokens must be <= 18446744073709551615")

        per = ConfigInputLimitType47Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType47")
        if cls is ConfigInputLimitType47:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_47 = cls(
                interactions_flex_cache_read_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_47 = cls(
                interactions_flex_cache_read_tokens=interactions_flex_cache_read_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_47
