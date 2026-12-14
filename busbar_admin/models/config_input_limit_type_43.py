from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_43_per import ConfigInputLimitType43Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType43")


@_attrs_define(repr=False)
class ConfigInputLimitType43:
    """
    Attributes:
        characters (int):
        per (ConfigInputLimitType43Per):
        pool (str | Unset):
    """

    characters: int

    per: ConfigInputLimitType43Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        characters = self.characters

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "characters": characters,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType43.from_dict requires a mapping")
        d = dict(src_dict)
        characters = d.pop("characters")
        if not isinstance(characters, int) or isinstance(characters, bool):
            raise TypeError("Expected an integer for characters")

        per = ConfigInputLimitType43Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType43")
        if cls is ConfigInputLimitType43:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_43 = cls(
                characters,
                per,
                pool,
            )
        else:
            config_input_limit_type_43 = cls(
                characters=characters,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_43
