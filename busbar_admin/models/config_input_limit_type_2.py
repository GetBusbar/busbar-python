from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_2_per import ConfigInputLimitType2Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType2")


@_attrs_define(repr=False)
class ConfigInputLimitType2:
    """
    Attributes:
        decision (int):
        per (ConfigInputLimitType2Per):
        pool (str | Unset):
    """

    decision: int

    per: ConfigInputLimitType2Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "decision": decision,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType2.from_dict requires a mapping")
        d = dict(src_dict)
        decision = d.pop("decision")
        if not isinstance(decision, int) or isinstance(decision, bool):
            raise TypeError("Expected an integer for decision")

        per = ConfigInputLimitType2Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType2")
        if cls is ConfigInputLimitType2:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_2 = cls(
                decision,
                per,
                pool,
            )
        else:
            config_input_limit_type_2 = cls(
                decision=decision,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_2
