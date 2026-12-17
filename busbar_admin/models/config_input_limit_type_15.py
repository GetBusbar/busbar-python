from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_15_per import ConfigInputLimitType15Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType15")


@_attrs_define(repr=False)
class ConfigInputLimitType15:
    """
    Attributes:
        audio_ms (int):
        per (ConfigInputLimitType15Per):
        pool (str | Unset):
    """

    audio_ms: int

    per: ConfigInputLimitType15Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.audio_ms, int) or isinstance(self.audio_ms, bool):
            raise TypeError("Expected an integer for audio_ms")
        if self.audio_ms < 0:
            raise ValueError("audio_ms must be >= 0")
        if self.audio_ms > 18446744073709551615:
            raise ValueError("audio_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.audio_ms, int) or isinstance(self.audio_ms, bool):
            raise TypeError("Expected an integer for audio_ms")
        if self.audio_ms < 0:
            raise ValueError("audio_ms must be >= 0")
        if self.audio_ms > 18446744073709551615:
            raise ValueError("audio_ms must be <= 18446744073709551615")
        audio_ms = self.audio_ms

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "audio_ms": audio_ms,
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
            raise TypeError("ConfigInputLimitType15.from_dict requires a mapping")
        d = dict(src_dict)
        audio_ms = d.pop("audio_ms")
        if not isinstance(audio_ms, int) or isinstance(audio_ms, bool):
            raise TypeError("Expected an integer for audio_ms")
        if audio_ms < 0:
            raise ValueError("audio_ms must be >= 0")
        if audio_ms > 18446744073709551615:
            raise ValueError("audio_ms must be <= 18446744073709551615")

        per = ConfigInputLimitType15Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType15")
        if cls is ConfigInputLimitType15:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_15 = cls(
                audio_ms,
                per,
                pool,
            )
        else:
            config_input_limit_type_15 = cls(
                audio_ms=audio_ms,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_15
