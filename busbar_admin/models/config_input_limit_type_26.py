from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_26_per import ConfigInputLimitType26Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType26")


@_attrs_define(repr=False)
class ConfigInputLimitType26:
    """
    Attributes:
        cache_write_12h (int):
        per (ConfigInputLimitType26Per):
        pool (str | Unset):
    """

    cache_write_12h: int

    per: ConfigInputLimitType26Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cache_write_12h = self.cache_write_12h

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "cache_write_12h": cache_write_12h,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType26.from_dict requires a mapping")
        d = dict(src_dict)
        cache_write_12h = d.pop("cache_write_12h")
        if not isinstance(cache_write_12h, int) or isinstance(cache_write_12h, bool):
            raise TypeError("Expected an integer for cache_write_12h")

        per = ConfigInputLimitType26Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType26")
        if cls is ConfigInputLimitType26:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_26 = cls(
                cache_write_12h,
                per,
                pool,
            )
        else:
            config_input_limit_type_26 = cls(
                cache_write_12h=cache_write_12h,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_26
