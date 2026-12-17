from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_8_per import ConfigInputLimitType8Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType8")


@_attrs_define(repr=False)
class ConfigInputLimitType8:
    """
    Attributes:
        cache_read (int):
        per (ConfigInputLimitType8Per):
        pool (str | Unset):
    """

    cache_read: int

    per: ConfigInputLimitType8Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.cache_read, int) or isinstance(self.cache_read, bool):
            raise TypeError("Expected an integer for cache_read")
        if self.cache_read < 0:
            raise ValueError("cache_read must be >= 0")
        if self.cache_read > 18446744073709551615:
            raise ValueError("cache_read must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.cache_read, int) or isinstance(self.cache_read, bool):
            raise TypeError("Expected an integer for cache_read")
        if self.cache_read < 0:
            raise ValueError("cache_read must be >= 0")
        if self.cache_read > 18446744073709551615:
            raise ValueError("cache_read must be <= 18446744073709551615")
        cache_read = self.cache_read

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "cache_read": cache_read,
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
            raise TypeError("ConfigInputLimitType8.from_dict requires a mapping")
        d = dict(src_dict)
        cache_read = d.pop("cache_read")
        if not isinstance(cache_read, int) or isinstance(cache_read, bool):
            raise TypeError("Expected an integer for cache_read")
        if cache_read < 0:
            raise ValueError("cache_read must be >= 0")
        if cache_read > 18446744073709551615:
            raise ValueError("cache_read must be <= 18446744073709551615")

        per = ConfigInputLimitType8Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType8")
        if cls is ConfigInputLimitType8:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_8 = cls(
                cache_read,
                per,
                pool,
            )
        else:
            config_input_limit_type_8 = cls(
                cache_read=cache_read,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_8
