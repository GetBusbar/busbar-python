from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_60_per import ConfigInputLimitType60Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType60")


@_attrs_define(repr=False)
class ConfigInputLimitType60:
    """
    Attributes:
        per (ConfigInputLimitType60Per):
        video_tokens_in (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType60Per

    video_tokens_in: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.video_tokens_in, int) or isinstance(self.video_tokens_in, bool):
            raise TypeError("Expected an integer for video_tokens_in")
        if self.video_tokens_in < 0:
            raise ValueError("video_tokens_in must be >= 0")
        if self.video_tokens_in > 18446744073709551615:
            raise ValueError("video_tokens_in must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.video_tokens_in, int) or isinstance(self.video_tokens_in, bool):
            raise TypeError("Expected an integer for video_tokens_in")
        if self.video_tokens_in < 0:
            raise ValueError("video_tokens_in must be >= 0")
        if self.video_tokens_in > 18446744073709551615:
            raise ValueError("video_tokens_in must be <= 18446744073709551615")
        video_tokens_in = self.video_tokens_in

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "video_tokens_in": video_tokens_in,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType60.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType60Per(d.pop("per"))

        video_tokens_in = d.pop("video_tokens_in")
        if not isinstance(video_tokens_in, int) or isinstance(video_tokens_in, bool):
            raise TypeError("Expected an integer for video_tokens_in")
        if video_tokens_in < 0:
            raise ValueError("video_tokens_in must be >= 0")
        if video_tokens_in > 18446744073709551615:
            raise ValueError("video_tokens_in must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType60")
        if cls is ConfigInputLimitType60:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_60 = cls(
                per,
                video_tokens_in,
                pool,
            )
        else:
            config_input_limit_type_60 = cls(
                per=per,
                video_tokens_in=video_tokens_in,
                pool=pool,
            )

        return config_input_limit_type_60
