from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_27_per import ConfigInputLimitType27Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType27")


@_attrs_define(repr=False)
class ConfigInputLimitType27:
    """
    Attributes:
        code_execution_requests (int):
        per (ConfigInputLimitType27Per):
        pool (str | Unset):
    """

    code_execution_requests: int

    per: ConfigInputLimitType27Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code_execution_requests = self.code_execution_requests

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "code_execution_requests": code_execution_requests,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType27.from_dict requires a mapping")
        d = dict(src_dict)
        code_execution_requests = d.pop("code_execution_requests")
        if not isinstance(code_execution_requests, int) or isinstance(code_execution_requests, bool):
            raise TypeError("Expected an integer for code_execution_requests")

        per = ConfigInputLimitType27Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType27")
        if cls is ConfigInputLimitType27:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_27 = cls(
                code_execution_requests,
                per,
                pool,
            )
        else:
            config_input_limit_type_27 = cls(
                code_execution_requests=code_execution_requests,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_27
