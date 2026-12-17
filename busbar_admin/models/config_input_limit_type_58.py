from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_58_per import ConfigInputLimitType58Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType58")


@_attrs_define(repr=False)
class ConfigInputLimitType58:
    """
    Attributes:
        audio_seconds_in (int):
        per (ConfigInputLimitType58Per):
        pool (str | Unset):
    """

    audio_seconds_in: int

    per: ConfigInputLimitType58Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.audio_seconds_in, int) or isinstance(self.audio_seconds_in, bool):
            raise TypeError("Expected an integer for audio_seconds_in")
        if self.audio_seconds_in < 0:
            raise ValueError("audio_seconds_in must be >= 0")
        if self.audio_seconds_in > 18446744073709551615:
            raise ValueError("audio_seconds_in must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.audio_seconds_in, int) or isinstance(self.audio_seconds_in, bool):
            raise TypeError("Expected an integer for audio_seconds_in")
        if self.audio_seconds_in < 0:
            raise ValueError("audio_seconds_in must be >= 0")
        if self.audio_seconds_in > 18446744073709551615:
            raise ValueError("audio_seconds_in must be <= 18446744073709551615")
        audio_seconds_in = self.audio_seconds_in

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "audio_seconds_in": audio_seconds_in,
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
            raise TypeError("ConfigInputLimitType58.from_dict requires a mapping")
        d = dict(src_dict)
        audio_seconds_in = d.pop("audio_seconds_in")
        if not isinstance(audio_seconds_in, int) or isinstance(audio_seconds_in, bool):
            raise TypeError("Expected an integer for audio_seconds_in")
        if audio_seconds_in < 0:
            raise ValueError("audio_seconds_in must be >= 0")
        if audio_seconds_in > 18446744073709551615:
            raise ValueError("audio_seconds_in must be <= 18446744073709551615")

        per = ConfigInputLimitType58Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType58")
        if cls is ConfigInputLimitType58:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_58 = cls(
                audio_seconds_in,
                per,
                pool,
            )
        else:
            config_input_limit_type_58 = cls(
                audio_seconds_in=audio_seconds_in,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_58
