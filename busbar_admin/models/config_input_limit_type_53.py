from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_53_per import ConfigInputLimitType53Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType53")


@_attrs_define(repr=False)
class ConfigInputLimitType53:
    """
    Attributes:
        bytes_ (int):
        per (ConfigInputLimitType53Per):
        pool (str | Unset):
    """

    bytes_: int

    per: ConfigInputLimitType53Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.bytes_, int) or isinstance(self.bytes_, bool):
            raise TypeError("Expected an integer for bytes")
        if self.bytes_ < 0:
            raise ValueError("bytes must be >= 0")
        if self.bytes_ > 18446744073709551615:
            raise ValueError("bytes must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.bytes_, int) or isinstance(self.bytes_, bool):
            raise TypeError("Expected an integer for bytes")
        if self.bytes_ < 0:
            raise ValueError("bytes must be >= 0")
        if self.bytes_ > 18446744073709551615:
            raise ValueError("bytes must be <= 18446744073709551615")
        bytes_ = self.bytes_

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "bytes": bytes_,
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
            raise TypeError("ConfigInputLimitType53.from_dict requires a mapping")
        d = dict(src_dict)
        bytes_ = d.pop("bytes")
        if not isinstance(bytes_, int) or isinstance(bytes_, bool):
            raise TypeError("Expected an integer for bytes")
        if bytes_ < 0:
            raise ValueError("bytes must be >= 0")
        if bytes_ > 18446744073709551615:
            raise ValueError("bytes must be <= 18446744073709551615")

        per = ConfigInputLimitType53Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType53")
        if cls is ConfigInputLimitType53:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_53 = cls(
                bytes_,
                per,
                pool,
            )
        else:
            config_input_limit_type_53 = cls(
                bytes_=bytes_,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_53
