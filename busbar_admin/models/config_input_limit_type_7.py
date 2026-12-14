from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_7_per import ConfigInputLimitType7Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType7")


@_attrs_define(repr=False)
class ConfigInputLimitType7:
    """
    Attributes:
        output (int):
        per (ConfigInputLimitType7Per):
        pool (str | Unset):
    """

    output: int

    per: ConfigInputLimitType7Per

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        output = self.output

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "output": output,
            "per": per,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType7.from_dict requires a mapping")
        d = dict(src_dict)
        output = d.pop("output")
        if not isinstance(output, int) or isinstance(output, bool):
            raise TypeError("Expected an integer for output")

        per = ConfigInputLimitType7Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType7")
        if cls is ConfigInputLimitType7:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_7 = cls(
                output,
                per,
                pool,
            )
        else:
            config_input_limit_type_7 = cls(
                output=output,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_7
