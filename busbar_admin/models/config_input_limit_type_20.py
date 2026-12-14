from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_20_per import ConfigInputLimitType20Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType20")


@_attrs_define(repr=False)
class ConfigInputLimitType20:
    """
    Attributes:
        guardrail_contextual_grounding_policy_units (int):
        per (ConfigInputLimitType20Per):
        pool (str | Unset):
    """

    guardrail_contextual_grounding_policy_units: int

    per: ConfigInputLimitType20Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        guardrail_contextual_grounding_policy_units = self.guardrail_contextual_grounding_policy_units

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "guardrail_contextual_grounding_policy_units": guardrail_contextual_grounding_policy_units,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType20.from_dict requires a mapping")
        d = dict(src_dict)
        guardrail_contextual_grounding_policy_units = d.pop("guardrail_contextual_grounding_policy_units")
        if not isinstance(guardrail_contextual_grounding_policy_units, int) or isinstance(
            guardrail_contextual_grounding_policy_units, bool
        ):
            raise TypeError("Expected an integer for guardrail_contextual_grounding_policy_units")

        per = ConfigInputLimitType20Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType20")
        if cls is ConfigInputLimitType20:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_20 = cls(
                guardrail_contextual_grounding_policy_units,
                per,
                pool,
            )
        else:
            config_input_limit_type_20 = cls(
                guardrail_contextual_grounding_policy_units=guardrail_contextual_grounding_policy_units,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_20
