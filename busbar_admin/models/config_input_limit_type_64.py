from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_64_per import ConfigInputLimitType64Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType64")


@_attrs_define(repr=False)
class ConfigInputLimitType64:
    """
    Attributes:
        a2a_response_bytes (int):
        per (ConfigInputLimitType64Per):
        pool (str | Unset):
    """

    a2a_response_bytes: int

    per: ConfigInputLimitType64Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.a2a_response_bytes, int) or isinstance(self.a2a_response_bytes, bool):
            raise TypeError("Expected an integer for a2a.response_bytes")
        if self.a2a_response_bytes < 0:
            raise ValueError("a2a.response_bytes must be >= 0")
        if self.a2a_response_bytes > 18446744073709551615:
            raise ValueError("a2a.response_bytes must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.a2a_response_bytes, int) or isinstance(self.a2a_response_bytes, bool):
            raise TypeError("Expected an integer for a2a.response_bytes")
        if self.a2a_response_bytes < 0:
            raise ValueError("a2a.response_bytes must be >= 0")
        if self.a2a_response_bytes > 18446744073709551615:
            raise ValueError("a2a.response_bytes must be <= 18446744073709551615")
        a2a_response_bytes = self.a2a_response_bytes

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "a2a.response_bytes": a2a_response_bytes,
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
            raise TypeError("ConfigInputLimitType64.from_dict requires a mapping")
        d = dict(src_dict)
        a2a_response_bytes = d.pop("a2a.response_bytes")
        if not isinstance(a2a_response_bytes, int) or isinstance(a2a_response_bytes, bool):
            raise TypeError("Expected an integer for a2a.response_bytes")
        if a2a_response_bytes < 0:
            raise ValueError("a2a.response_bytes must be >= 0")
        if a2a_response_bytes > 18446744073709551615:
            raise ValueError("a2a.response_bytes must be <= 18446744073709551615")

        per = ConfigInputLimitType64Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType64")
        if cls is ConfigInputLimitType64:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_64 = cls(
                a2a_response_bytes,
                per,
                pool,
            )
        else:
            config_input_limit_type_64 = cls(
                a2a_response_bytes=a2a_response_bytes,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_64
