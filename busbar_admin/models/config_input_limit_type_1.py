from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_1_per import ConfigInputLimitType1Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType1")


@_attrs_define(repr=False)
class ConfigInputLimitType1:
    """
    Attributes:
        per (ConfigInputLimitType1Per):
        tokens (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType1Per

    tokens: int

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        tokens = self.tokens

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "tokens": tokens,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType1.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType1Per(d.pop("per"))

        tokens = d.pop("tokens")
        if not isinstance(tokens, int) or isinstance(tokens, bool):
            raise TypeError("Expected an integer for tokens")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType1")
        if cls is ConfigInputLimitType1:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_1 = cls(
                per,
                tokens,
                pool,
            )
        else:
            config_input_limit_type_1 = cls(
                per=per,
                tokens=tokens,
                pool=pool,
            )

        return config_input_limit_type_1
