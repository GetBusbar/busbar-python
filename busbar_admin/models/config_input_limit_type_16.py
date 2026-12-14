from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_16_per import ConfigInputLimitType16Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType16")


@_attrs_define(repr=False)
class ConfigInputLimitType16:
    """
    Attributes:
        guardrail_automated_reasoning_policies (int):
        per (ConfigInputLimitType16Per):
        pool (str | Unset):
    """

    guardrail_automated_reasoning_policies: int

    per: ConfigInputLimitType16Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        guardrail_automated_reasoning_policies = self.guardrail_automated_reasoning_policies

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "guardrail_automated_reasoning_policies": guardrail_automated_reasoning_policies,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType16.from_dict requires a mapping")
        d = dict(src_dict)
        guardrail_automated_reasoning_policies = d.pop("guardrail_automated_reasoning_policies")
        if not isinstance(guardrail_automated_reasoning_policies, int) or isinstance(
            guardrail_automated_reasoning_policies, bool
        ):
            raise TypeError("Expected an integer for guardrail_automated_reasoning_policies")

        per = ConfigInputLimitType16Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType16")
        if cls is ConfigInputLimitType16:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_16 = cls(
                guardrail_automated_reasoning_policies,
                per,
                pool,
            )
        else:
            config_input_limit_type_16 = cls(
                guardrail_automated_reasoning_policies=guardrail_automated_reasoning_policies,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_16
