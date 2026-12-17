from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_17_per import ConfigInputLimitType17Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType17")


@_attrs_define(repr=False)
class ConfigInputLimitType17:
    """
    Attributes:
        guardrail_automated_reasoning_policy_units (int):
        per (ConfigInputLimitType17Per):
        pool (str | Unset):
    """

    guardrail_automated_reasoning_policy_units: int

    per: ConfigInputLimitType17Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if isinstance(self.guardrail_automated_reasoning_policy_units, int) and not isinstance(
            self.guardrail_automated_reasoning_policy_units, bool
        ):
            if self.guardrail_automated_reasoning_policy_units < 0:
                raise ValueError("guardrail_automated_reasoning_policy_units must be >= 0")
            if self.guardrail_automated_reasoning_policy_units > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policy_units must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.guardrail_automated_reasoning_policy_units, int) and not isinstance(
            self.guardrail_automated_reasoning_policy_units, bool
        ):
            if self.guardrail_automated_reasoning_policy_units < 0:
                raise ValueError("guardrail_automated_reasoning_policy_units must be >= 0")
            if self.guardrail_automated_reasoning_policy_units > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policy_units must be <= 18446744073709551615")
        guardrail_automated_reasoning_policy_units = self.guardrail_automated_reasoning_policy_units

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "guardrail_automated_reasoning_policy_units": guardrail_automated_reasoning_policy_units,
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
            raise TypeError("ConfigInputLimitType17.from_dict requires a mapping")
        d = dict(src_dict)
        guardrail_automated_reasoning_policy_units = d.pop("guardrail_automated_reasoning_policy_units")
        if not isinstance(guardrail_automated_reasoning_policy_units, int) or isinstance(
            guardrail_automated_reasoning_policy_units, bool
        ):
            raise TypeError("Expected an integer for guardrail_automated_reasoning_policy_units")
        if isinstance(guardrail_automated_reasoning_policy_units, int) and not isinstance(
            guardrail_automated_reasoning_policy_units, bool
        ):
            if guardrail_automated_reasoning_policy_units < 0:
                raise ValueError("guardrail_automated_reasoning_policy_units must be >= 0")
            if guardrail_automated_reasoning_policy_units > 18446744073709551615:
                raise ValueError("guardrail_automated_reasoning_policy_units must be <= 18446744073709551615")

        per = ConfigInputLimitType17Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType17")
        if cls is ConfigInputLimitType17:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_17 = cls(
                guardrail_automated_reasoning_policy_units,
                per,
                pool,
            )
        else:
            config_input_limit_type_17 = cls(
                guardrail_automated_reasoning_policy_units=guardrail_automated_reasoning_policy_units,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_17
