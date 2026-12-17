from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_16_per import ConfigInputLimitType16Per
from ..types import UNSET, Unset, to_standard_json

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

    def __attrs_post_init__(self) -> None:
        if isinstance(self.guardrail_automated_reasoning_policies, int) and not isinstance(
            self.guardrail_automated_reasoning_policies, bool
        ):
            if self.guardrail_automated_reasoning_policies < 0:
                raise ValueError("guardrail_automated_reasoning_policies must be >= 0")
            if self.guardrail_automated_reasoning_policies > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policies must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.guardrail_automated_reasoning_policies, int) and not isinstance(
            self.guardrail_automated_reasoning_policies, bool
        ):
            if self.guardrail_automated_reasoning_policies < 0:
                raise ValueError("guardrail_automated_reasoning_policies must be >= 0")
            if self.guardrail_automated_reasoning_policies > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policies must be <= 18446744073709551615")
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

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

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
        if isinstance(guardrail_automated_reasoning_policies, int) and not isinstance(
            guardrail_automated_reasoning_policies, bool
        ):
            if guardrail_automated_reasoning_policies < 0:
                raise ValueError("guardrail_automated_reasoning_policies must be >= 0")
            if guardrail_automated_reasoning_policies > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policies must be <= 18446744073709551615")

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
