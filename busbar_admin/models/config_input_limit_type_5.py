from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_5_per import ConfigInputLimitType5Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType5")


@_attrs_define(repr=False)
class ConfigInputLimitType5:
    """
    Attributes:
        output_tokens (int):
        per (ConfigInputLimitType5Per):
        pool (str | Unset):
    """

    output_tokens: int

    per: ConfigInputLimitType5Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.output_tokens, int) or isinstance(self.output_tokens, bool):
            raise TypeError("Expected an integer for output_tokens")
        if self.output_tokens < 0:
            raise ValueError("output_tokens must be >= 0")
        if self.output_tokens > 18446744073709551615:
            raise ValueError("output_tokens must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.output_tokens, int) or isinstance(self.output_tokens, bool):
            raise TypeError("Expected an integer for output_tokens")
        if self.output_tokens < 0:
            raise ValueError("output_tokens must be >= 0")
        if self.output_tokens > 18446744073709551615:
            raise ValueError("output_tokens must be <= 18446744073709551615")
        output_tokens = self.output_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "output_tokens": output_tokens,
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
            raise TypeError("ConfigInputLimitType5.from_dict requires a mapping")
        d = dict(src_dict)
        output_tokens = d.pop("output_tokens")
        if not isinstance(output_tokens, int) or isinstance(output_tokens, bool):
            raise TypeError("Expected an integer for output_tokens")
        if output_tokens < 0:
            raise ValueError("output_tokens must be >= 0")
        if output_tokens > 18446744073709551615:
            raise ValueError("output_tokens must be <= 18446744073709551615")

        per = ConfigInputLimitType5Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType5")
        if cls is ConfigInputLimitType5:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_5 = cls(
                output_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_5 = cls(
                output_tokens=output_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_5
