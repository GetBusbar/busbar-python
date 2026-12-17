from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_31_per import ConfigInputLimitType31Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType31")


@_attrs_define(repr=False)
class ConfigInputLimitType31:
    """
    Attributes:
        image_tool_uncached_image_input_tokens (int):
        per (ConfigInputLimitType31Per):
        pool (str | Unset):
    """

    image_tool_uncached_image_input_tokens: int

    per: ConfigInputLimitType31Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if isinstance(self.image_tool_uncached_image_input_tokens, int) and not isinstance(
            self.image_tool_uncached_image_input_tokens, bool
        ):
            if self.image_tool_uncached_image_input_tokens < 0:
                raise ValueError("image_tool_uncached_image_input_tokens must be >= 0")
            if self.image_tool_uncached_image_input_tokens > 18446744073709551615:
                raise ValueError("image_tool_uncached_image_input_tokens must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.image_tool_uncached_image_input_tokens, int) and not isinstance(
            self.image_tool_uncached_image_input_tokens, bool
        ):
            if self.image_tool_uncached_image_input_tokens < 0:
                raise ValueError("image_tool_uncached_image_input_tokens must be >= 0")
            if self.image_tool_uncached_image_input_tokens > 18446744073709551615:
                raise ValueError("image_tool_uncached_image_input_tokens must be <= 18446744073709551615")
        image_tool_uncached_image_input_tokens = self.image_tool_uncached_image_input_tokens

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "image_tool_uncached_image_input_tokens": image_tool_uncached_image_input_tokens,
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
            raise TypeError("ConfigInputLimitType31.from_dict requires a mapping")
        d = dict(src_dict)
        image_tool_uncached_image_input_tokens = d.pop("image_tool_uncached_image_input_tokens")
        if not isinstance(image_tool_uncached_image_input_tokens, int) or isinstance(
            image_tool_uncached_image_input_tokens, bool
        ):
            raise TypeError("Expected an integer for image_tool_uncached_image_input_tokens")
        if isinstance(image_tool_uncached_image_input_tokens, int) and not isinstance(
            image_tool_uncached_image_input_tokens, bool
        ):
            if image_tool_uncached_image_input_tokens < 0:
                raise ValueError("image_tool_uncached_image_input_tokens must be >= 0")
            if image_tool_uncached_image_input_tokens > 18446744073709551615:
                raise ValueError("image_tool_uncached_image_input_tokens must be <= 18446744073709551615")

        per = ConfigInputLimitType31Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType31")
        if cls is ConfigInputLimitType31:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_31 = cls(
                image_tool_uncached_image_input_tokens,
                per,
                pool,
            )
        else:
            config_input_limit_type_31 = cls(
                image_tool_uncached_image_input_tokens=image_tool_uncached_image_input_tokens,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_31
