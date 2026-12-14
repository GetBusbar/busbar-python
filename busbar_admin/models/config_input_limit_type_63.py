from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_63_per import ConfigInputLimitType63Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType63")


@_attrs_define(repr=False)
class ConfigInputLimitType63:
    """
    Attributes:
        a2a_request_bytes (int):
        per (ConfigInputLimitType63Per):
        pool (str | Unset):
    """

    a2a_request_bytes: int

    per: ConfigInputLimitType63Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        a2a_request_bytes = self.a2a_request_bytes

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "a2a.request_bytes": a2a_request_bytes,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType63.from_dict requires a mapping")
        d = dict(src_dict)
        a2a_request_bytes = d.pop("a2a.request_bytes")
        if not isinstance(a2a_request_bytes, int) or isinstance(a2a_request_bytes, bool):
            raise TypeError("Expected an integer for a2a.request_bytes")

        per = ConfigInputLimitType63Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType63")
        if cls is ConfigInputLimitType63:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_63 = cls(
                a2a_request_bytes,
                per,
                pool,
            )
        else:
            config_input_limit_type_63 = cls(
                a2a_request_bytes=a2a_request_bytes,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_63
