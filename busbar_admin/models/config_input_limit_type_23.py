from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_23_per import ConfigInputLimitType23Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType23")


@_attrs_define(repr=False)
class ConfigInputLimitType23:
    """
    Attributes:
        guardrail_topic_policy_units (int):
        per (ConfigInputLimitType23Per):
        pool (str | Unset):
    """

    guardrail_topic_policy_units: int

    per: ConfigInputLimitType23Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        guardrail_topic_policy_units = self.guardrail_topic_policy_units

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "guardrail_topic_policy_units": guardrail_topic_policy_units,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType23.from_dict requires a mapping")
        d = dict(src_dict)
        guardrail_topic_policy_units = d.pop("guardrail_topic_policy_units")
        if not isinstance(guardrail_topic_policy_units, int) or isinstance(guardrail_topic_policy_units, bool):
            raise TypeError("Expected an integer for guardrail_topic_policy_units")

        per = ConfigInputLimitType23Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType23")
        if cls is ConfigInputLimitType23:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_23 = cls(
                guardrail_topic_policy_units,
                per,
                pool,
            )
        else:
            config_input_limit_type_23 = cls(
                guardrail_topic_policy_units=guardrail_topic_policy_units,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_23
