from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_6_per import ConfigInputLimitType6Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType6")


@_attrs_define(repr=False)
class ConfigInputLimitType6:
    """
    Attributes:
        input_ (int):
        per (ConfigInputLimitType6Per):
        pool (str | Unset):
    """

    input_: int

    per: ConfigInputLimitType6Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.input_, int) or isinstance(self.input_, bool):
            raise TypeError("Expected an integer for input")
        if self.input_ < 0:
            raise ValueError("input must be >= 0")
        if self.input_ > 18446744073709551615:
            raise ValueError("input must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.input_, int) or isinstance(self.input_, bool):
            raise TypeError("Expected an integer for input")
        if self.input_ < 0:
            raise ValueError("input must be >= 0")
        if self.input_ > 18446744073709551615:
            raise ValueError("input must be <= 18446744073709551615")
        input_ = self.input_

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "input": input_,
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
            raise TypeError("ConfigInputLimitType6.from_dict requires a mapping")
        d = dict(src_dict)
        input_ = d.pop("input")
        if not isinstance(input_, int) or isinstance(input_, bool):
            raise TypeError("Expected an integer for input")
        if input_ < 0:
            raise ValueError("input must be >= 0")
        if input_ > 18446744073709551615:
            raise ValueError("input must be <= 18446744073709551615")

        per = ConfigInputLimitType6Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType6")
        if cls is ConfigInputLimitType6:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_6 = cls(
                input_,
                per,
                pool,
            )
        else:
            config_input_limit_type_6 = cls(
                input_=input_,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_6
