from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_40_per import ConfigInputLimitType40Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType40")


@_attrs_define(repr=False)
class ConfigInputLimitType40:
    """
    Attributes:
        image_generation_completed_calls (int):
        per (ConfigInputLimitType40Per):
        pool (str | Unset):
    """

    image_generation_completed_calls: int

    per: ConfigInputLimitType40Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        image_generation_completed_calls = self.image_generation_completed_calls

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "image_generation_completed_calls": image_generation_completed_calls,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType40.from_dict requires a mapping")
        d = dict(src_dict)
        image_generation_completed_calls = d.pop("image_generation_completed_calls")
        if not isinstance(image_generation_completed_calls, int) or isinstance(image_generation_completed_calls, bool):
            raise TypeError("Expected an integer for image_generation_completed_calls")

        per = ConfigInputLimitType40Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType40")
        if cls is ConfigInputLimitType40:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_40 = cls(
                image_generation_completed_calls,
                per,
                pool,
            )
        else:
            config_input_limit_type_40 = cls(
                image_generation_completed_calls=image_generation_completed_calls,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_40
