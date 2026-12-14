from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_25_per import ConfigInputLimitType25Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType25")


@_attrs_define(repr=False)
class ConfigInputLimitType25:
    """
    Attributes:
        cache_write_30m (int):
        per (ConfigInputLimitType25Per):
        pool (str | Unset):
    """

    cache_write_30m: int

    per: ConfigInputLimitType25Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cache_write_30m = self.cache_write_30m

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "cache_write_30m": cache_write_30m,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType25.from_dict requires a mapping")
        d = dict(src_dict)
        cache_write_30m = d.pop("cache_write_30m")
        if not isinstance(cache_write_30m, int) or isinstance(cache_write_30m, bool):
            raise TypeError("Expected an integer for cache_write_30m")

        per = ConfigInputLimitType25Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType25")
        if cls is ConfigInputLimitType25:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_25 = cls(
                cache_write_30m,
                per,
                pool,
            )
        else:
            config_input_limit_type_25 = cls(
                cache_write_30m=cache_write_30m,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_25
