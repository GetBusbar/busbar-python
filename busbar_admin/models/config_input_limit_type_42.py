from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_42_per import ConfigInputLimitType42Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType42")


@_attrs_define(repr=False)
class ConfigInputLimitType42:
    """
    Attributes:
        hosted_shell_completed_calls (int):
        per (ConfigInputLimitType42Per):
        pool (str | Unset):
    """

    hosted_shell_completed_calls: int

    per: ConfigInputLimitType42Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        hosted_shell_completed_calls = self.hosted_shell_completed_calls

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "hosted_shell_completed_calls": hosted_shell_completed_calls,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType42.from_dict requires a mapping")
        d = dict(src_dict)
        hosted_shell_completed_calls = d.pop("hosted_shell_completed_calls")
        if not isinstance(hosted_shell_completed_calls, int) or isinstance(hosted_shell_completed_calls, bool):
            raise TypeError("Expected an integer for hosted_shell_completed_calls")

        per = ConfigInputLimitType42Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType42")
        if cls is ConfigInputLimitType42:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_42 = cls(
                hosted_shell_completed_calls,
                per,
                pool,
            )
        else:
            config_input_limit_type_42 = cls(
                hosted_shell_completed_calls=hosted_shell_completed_calls,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_42
