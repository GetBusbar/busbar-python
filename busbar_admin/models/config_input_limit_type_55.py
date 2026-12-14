from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_55_per import ConfigInputLimitType55Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType55")


@_attrs_define(repr=False)
class ConfigInputLimitType55:
    """
    Attributes:
        audio_tokens_out (int):
        per (ConfigInputLimitType55Per):
        pool (str | Unset):
    """

    audio_tokens_out: int

    per: ConfigInputLimitType55Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        audio_tokens_out = self.audio_tokens_out

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "audio_tokens_out": audio_tokens_out,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType55.from_dict requires a mapping")
        d = dict(src_dict)
        audio_tokens_out = d.pop("audio_tokens_out")
        if not isinstance(audio_tokens_out, int) or isinstance(audio_tokens_out, bool):
            raise TypeError("Expected an integer for audio_tokens_out")

        per = ConfigInputLimitType55Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType55")
        if cls is ConfigInputLimitType55:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_55 = cls(
                audio_tokens_out,
                per,
                pool,
            )
        else:
            config_input_limit_type_55 = cls(
                audio_tokens_out=audio_tokens_out,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_55
