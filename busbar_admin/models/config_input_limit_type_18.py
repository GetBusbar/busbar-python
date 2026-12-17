from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_18_per import ConfigInputLimitType18Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType18")


@_attrs_define(repr=False)
class ConfigInputLimitType18:
    """
    Attributes:
        guardrail_content_policy_image_units (int):
        per (ConfigInputLimitType18Per):
        pool (str | Unset):
    """

    guardrail_content_policy_image_units: int

    per: ConfigInputLimitType18Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if isinstance(self.guardrail_content_policy_image_units, int) and not isinstance(
            self.guardrail_content_policy_image_units, bool
        ):
            if self.guardrail_content_policy_image_units < 0:
                raise ValueError("guardrail_content_policy_image_units must be >= 0")
            if self.guardrail_content_policy_image_units > 18446744073709551615:
                raise ValueError("guardrail_content_policy_image_units must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if isinstance(self.guardrail_content_policy_image_units, int) and not isinstance(
            self.guardrail_content_policy_image_units, bool
        ):
            if self.guardrail_content_policy_image_units < 0:
                raise ValueError("guardrail_content_policy_image_units must be >= 0")
            if self.guardrail_content_policy_image_units > 18446744073709551615:
                raise ValueError("guardrail_content_policy_image_units must be <= 18446744073709551615")
        guardrail_content_policy_image_units = self.guardrail_content_policy_image_units

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "guardrail_content_policy_image_units": guardrail_content_policy_image_units,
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
            raise TypeError("ConfigInputLimitType18.from_dict requires a mapping")
        d = dict(src_dict)
        guardrail_content_policy_image_units = d.pop("guardrail_content_policy_image_units")
        if not isinstance(guardrail_content_policy_image_units, int) or isinstance(
            guardrail_content_policy_image_units, bool
        ):
            raise TypeError("Expected an integer for guardrail_content_policy_image_units")
        if isinstance(guardrail_content_policy_image_units, int) and not isinstance(
            guardrail_content_policy_image_units, bool
        ):
            if guardrail_content_policy_image_units < 0:
                raise ValueError("guardrail_content_policy_image_units must be >= 0")
            if guardrail_content_policy_image_units > 18446744073709551615:
                raise ValueError("guardrail_content_policy_image_units must be <= 18446744073709551615")

        per = ConfigInputLimitType18Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType18")
        if cls is ConfigInputLimitType18:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_18 = cls(
                guardrail_content_policy_image_units,
                per,
                pool,
            )
        else:
            config_input_limit_type_18 = cls(
                guardrail_content_policy_image_units=guardrail_content_policy_image_units,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_18
