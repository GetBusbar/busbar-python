from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_13_per import ConfigInputLimitType13Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType13")


@_attrs_define(repr=False)
class ConfigInputLimitType13:
    """
    Attributes:
        per (ConfigInputLimitType13Per):
        unitemized_tokens (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType13Per

    unitemized_tokens: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.unitemized_tokens, int) or isinstance(self.unitemized_tokens, bool):
            raise TypeError("Expected an integer for unitemized_tokens")
        if self.unitemized_tokens < 0:
            raise ValueError("unitemized_tokens must be >= 0")
        if self.unitemized_tokens > 18446744073709551615:
            raise ValueError("unitemized_tokens must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.unitemized_tokens, int) or isinstance(self.unitemized_tokens, bool):
            raise TypeError("Expected an integer for unitemized_tokens")
        if self.unitemized_tokens < 0:
            raise ValueError("unitemized_tokens must be >= 0")
        if self.unitemized_tokens > 18446744073709551615:
            raise ValueError("unitemized_tokens must be <= 18446744073709551615")
        unitemized_tokens = self.unitemized_tokens

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "unitemized_tokens": unitemized_tokens,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType13.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType13Per(d.pop("per"))

        unitemized_tokens = d.pop("unitemized_tokens")
        if not isinstance(unitemized_tokens, int) or isinstance(unitemized_tokens, bool):
            raise TypeError("Expected an integer for unitemized_tokens")
        if unitemized_tokens < 0:
            raise ValueError("unitemized_tokens must be >= 0")
        if unitemized_tokens > 18446744073709551615:
            raise ValueError("unitemized_tokens must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType13")
        if cls is ConfigInputLimitType13:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_13 = cls(
                per,
                unitemized_tokens,
                pool,
            )
        else:
            config_input_limit_type_13 = cls(
                per=per,
                unitemized_tokens=unitemized_tokens,
                pool=pool,
            )

        return config_input_limit_type_13
