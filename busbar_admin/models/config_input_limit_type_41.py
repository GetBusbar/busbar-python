from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_41_per import ConfigInputLimitType41Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType41")


@_attrs_define(repr=False)
class ConfigInputLimitType41:
    """
    Attributes:
        code_interpreter_completed_calls (int):
        per (ConfigInputLimitType41Per):
        pool (str | Unset):
    """

    code_interpreter_completed_calls: int

    per: ConfigInputLimitType41Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.code_interpreter_completed_calls, int) or isinstance(
            self.code_interpreter_completed_calls, bool
        ):
            raise TypeError("Expected an integer for code_interpreter_completed_calls")
        if self.code_interpreter_completed_calls < 0:
            raise ValueError("code_interpreter_completed_calls must be >= 0")
        if self.code_interpreter_completed_calls > 18446744073709551615:
            raise ValueError("code_interpreter_completed_calls must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.code_interpreter_completed_calls, int) or isinstance(
            self.code_interpreter_completed_calls, bool
        ):
            raise TypeError("Expected an integer for code_interpreter_completed_calls")
        if self.code_interpreter_completed_calls < 0:
            raise ValueError("code_interpreter_completed_calls must be >= 0")
        if self.code_interpreter_completed_calls > 18446744073709551615:
            raise ValueError("code_interpreter_completed_calls must be <= 18446744073709551615")
        code_interpreter_completed_calls = self.code_interpreter_completed_calls

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "code_interpreter_completed_calls": code_interpreter_completed_calls,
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
            raise TypeError("ConfigInputLimitType41.from_dict requires a mapping")
        d = dict(src_dict)
        code_interpreter_completed_calls = d.pop("code_interpreter_completed_calls")
        if not isinstance(code_interpreter_completed_calls, int) or isinstance(code_interpreter_completed_calls, bool):
            raise TypeError("Expected an integer for code_interpreter_completed_calls")
        if code_interpreter_completed_calls < 0:
            raise ValueError("code_interpreter_completed_calls must be >= 0")
        if code_interpreter_completed_calls > 18446744073709551615:
            raise ValueError("code_interpreter_completed_calls must be <= 18446744073709551615")

        per = ConfigInputLimitType41Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType41")
        if cls is ConfigInputLimitType41:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_41 = cls(
                code_interpreter_completed_calls,
                per,
                pool,
            )
        else:
            config_input_limit_type_41 = cls(
                code_interpreter_completed_calls=code_interpreter_completed_calls,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_41
