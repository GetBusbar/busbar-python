from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_62_per import ConfigInputLimitType62Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType62")


@_attrs_define(repr=False)
class ConfigInputLimitType62:
    """
    Attributes:
        per (ConfigInputLimitType62Per):
        session_ms (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType62Per

    session_ms: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.session_ms, int) or isinstance(self.session_ms, bool):
            raise TypeError("Expected an integer for session_ms")
        if self.session_ms < 0:
            raise ValueError("session_ms must be >= 0")
        if self.session_ms > 18446744073709551615:
            raise ValueError("session_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.session_ms, int) or isinstance(self.session_ms, bool):
            raise TypeError("Expected an integer for session_ms")
        if self.session_ms < 0:
            raise ValueError("session_ms must be >= 0")
        if self.session_ms > 18446744073709551615:
            raise ValueError("session_ms must be <= 18446744073709551615")
        session_ms = self.session_ms

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "session_ms": session_ms,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType62.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType62Per(d.pop("per"))

        session_ms = d.pop("session_ms")
        if not isinstance(session_ms, int) or isinstance(session_ms, bool):
            raise TypeError("Expected an integer for session_ms")
        if session_ms < 0:
            raise ValueError("session_ms must be >= 0")
        if session_ms > 18446744073709551615:
            raise ValueError("session_ms must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType62")
        if cls is ConfigInputLimitType62:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_62 = cls(
                per,
                session_ms,
                pool,
            )
        else:
            config_input_limit_type_62 = cls(
                per=per,
                session_ms=session_ms,
                pool=pool,
            )

        return config_input_limit_type_62
