from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_57_per import ConfigInputLimitType57Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType57")


@_attrs_define(repr=False)
class ConfigInputLimitType57:
    """
    Attributes:
        per (ConfigInputLimitType57Per):
        text_tokens_out (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType57Per

    text_tokens_out: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.text_tokens_out, int) or isinstance(self.text_tokens_out, bool):
            raise TypeError("Expected an integer for text_tokens_out")
        if self.text_tokens_out < 0:
            raise ValueError("text_tokens_out must be >= 0")
        if self.text_tokens_out > 18446744073709551615:
            raise ValueError("text_tokens_out must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.text_tokens_out, int) or isinstance(self.text_tokens_out, bool):
            raise TypeError("Expected an integer for text_tokens_out")
        if self.text_tokens_out < 0:
            raise ValueError("text_tokens_out must be >= 0")
        if self.text_tokens_out > 18446744073709551615:
            raise ValueError("text_tokens_out must be <= 18446744073709551615")
        text_tokens_out = self.text_tokens_out

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "text_tokens_out": text_tokens_out,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType57.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType57Per(d.pop("per"))

        text_tokens_out = d.pop("text_tokens_out")
        if not isinstance(text_tokens_out, int) or isinstance(text_tokens_out, bool):
            raise TypeError("Expected an integer for text_tokens_out")
        if text_tokens_out < 0:
            raise ValueError("text_tokens_out must be >= 0")
        if text_tokens_out > 18446744073709551615:
            raise ValueError("text_tokens_out must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType57")
        if cls is ConfigInputLimitType57:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_57 = cls(
                per,
                text_tokens_out,
                pool,
            )
        else:
            config_input_limit_type_57 = cls(
                per=per,
                text_tokens_out=text_tokens_out,
                pool=pool,
            )

        return config_input_limit_type_57
