from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_9_per import ConfigInputLimitType9Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType9")


@_attrs_define(repr=False)
class ConfigInputLimitType9:
    """
    Attributes:
        cache_write (int):
        per (ConfigInputLimitType9Per):
        pool (str | Unset):
    """

    cache_write: int

    per: ConfigInputLimitType9Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.cache_write, int) or isinstance(self.cache_write, bool):
            raise TypeError("Expected an integer for cache_write")
        if self.cache_write < 0:
            raise ValueError("cache_write must be >= 0")
        if self.cache_write > 18446744073709551615:
            raise ValueError("cache_write must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.cache_write, int) or isinstance(self.cache_write, bool):
            raise TypeError("Expected an integer for cache_write")
        if self.cache_write < 0:
            raise ValueError("cache_write must be >= 0")
        if self.cache_write > 18446744073709551615:
            raise ValueError("cache_write must be <= 18446744073709551615")
        cache_write = self.cache_write

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "cache_write": cache_write,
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
            raise TypeError("ConfigInputLimitType9.from_dict requires a mapping")
        d = dict(src_dict)
        cache_write = d.pop("cache_write")
        if not isinstance(cache_write, int) or isinstance(cache_write, bool):
            raise TypeError("Expected an integer for cache_write")
        if cache_write < 0:
            raise ValueError("cache_write must be >= 0")
        if cache_write > 18446744073709551615:
            raise ValueError("cache_write must be <= 18446744073709551615")

        per = ConfigInputLimitType9Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType9")
        if cls is ConfigInputLimitType9:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_9 = cls(
                cache_write,
                per,
                pool,
            )
        else:
            config_input_limit_type_9 = cls(
                cache_write=cache_write,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_9
