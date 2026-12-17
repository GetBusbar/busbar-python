from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_54_per import ConfigInputLimitType54Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType54")


@_attrs_define(repr=False)
class ConfigInputLimitType54:
    """
    Attributes:
        audio_tokens_in (int):
        per (ConfigInputLimitType54Per):
        pool (str | Unset):
    """

    audio_tokens_in: int

    per: ConfigInputLimitType54Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.audio_tokens_in, int) or isinstance(self.audio_tokens_in, bool):
            raise TypeError("Expected an integer for audio_tokens_in")
        if self.audio_tokens_in < 0:
            raise ValueError("audio_tokens_in must be >= 0")
        if self.audio_tokens_in > 18446744073709551615:
            raise ValueError("audio_tokens_in must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.audio_tokens_in, int) or isinstance(self.audio_tokens_in, bool):
            raise TypeError("Expected an integer for audio_tokens_in")
        if self.audio_tokens_in < 0:
            raise ValueError("audio_tokens_in must be >= 0")
        if self.audio_tokens_in > 18446744073709551615:
            raise ValueError("audio_tokens_in must be <= 18446744073709551615")
        audio_tokens_in = self.audio_tokens_in

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "audio_tokens_in": audio_tokens_in,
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
            raise TypeError("ConfigInputLimitType54.from_dict requires a mapping")
        d = dict(src_dict)
        audio_tokens_in = d.pop("audio_tokens_in")
        if not isinstance(audio_tokens_in, int) or isinstance(audio_tokens_in, bool):
            raise TypeError("Expected an integer for audio_tokens_in")
        if audio_tokens_in < 0:
            raise ValueError("audio_tokens_in must be >= 0")
        if audio_tokens_in > 18446744073709551615:
            raise ValueError("audio_tokens_in must be <= 18446744073709551615")

        per = ConfigInputLimitType54Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType54")
        if cls is ConfigInputLimitType54:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_54 = cls(
                audio_tokens_in,
                per,
                pool,
            )
        else:
            config_input_limit_type_54 = cls(
                audio_tokens_in=audio_tokens_in,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_54
