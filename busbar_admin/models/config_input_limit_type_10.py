from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_10_per import ConfigInputLimitType10Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType10")


@_attrs_define(repr=False)
class ConfigInputLimitType10:
    """
    Attributes:
        per (ConfigInputLimitType10Per):
        search_units (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType10Per

    search_units: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.search_units, int) or isinstance(self.search_units, bool):
            raise TypeError("Expected an integer for search_units")
        if self.search_units < 0:
            raise ValueError("search_units must be >= 0")
        if self.search_units > 18446744073709551615:
            raise ValueError("search_units must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.search_units, int) or isinstance(self.search_units, bool):
            raise TypeError("Expected an integer for search_units")
        if self.search_units < 0:
            raise ValueError("search_units must be >= 0")
        if self.search_units > 18446744073709551615:
            raise ValueError("search_units must be <= 18446744073709551615")
        search_units = self.search_units

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "search_units": search_units,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType10.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType10Per(d.pop("per"))

        search_units = d.pop("search_units")
        if not isinstance(search_units, int) or isinstance(search_units, bool):
            raise TypeError("Expected an integer for search_units")
        if search_units < 0:
            raise ValueError("search_units must be >= 0")
        if search_units > 18446744073709551615:
            raise ValueError("search_units must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType10")
        if cls is ConfigInputLimitType10:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_10 = cls(
                per,
                search_units,
                pool,
            )
        else:
            config_input_limit_type_10 = cls(
                per=per,
                search_units=search_units,
                pool=pool,
            )

        return config_input_limit_type_10
