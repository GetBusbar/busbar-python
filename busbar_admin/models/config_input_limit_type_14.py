from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_14_per import ConfigInputLimitType14Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType14")


@_attrs_define(repr=False)
class ConfigInputLimitType14:
    """
    Attributes:
        images (int):
        per (ConfigInputLimitType14Per):
        pool (str | Unset):
    """

    images: int

    per: ConfigInputLimitType14Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        images = self.images

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "images": images,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType14.from_dict requires a mapping")
        d = dict(src_dict)
        images = d.pop("images")
        if not isinstance(images, int) or isinstance(images, bool):
            raise TypeError("Expected an integer for images")

        per = ConfigInputLimitType14Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType14")
        if cls is ConfigInputLimitType14:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_14 = cls(
                images,
                per,
                pool,
            )
        else:
            config_input_limit_type_14 = cls(
                images=images,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_14
