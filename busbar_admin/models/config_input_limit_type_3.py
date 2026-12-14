from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_3_per import ConfigInputLimitType3Per
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigInputLimitType3")


@_attrs_define(repr=False)
class ConfigInputLimitType3:
    """
    Attributes:
        per (ConfigInputLimitType3Per):
        request (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType3Per

    request: int

    pool: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        request = self.request

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "request": request,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType3.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType3Per(d.pop("per"))

        request = d.pop("request")
        if not isinstance(request, int) or isinstance(request, bool):
            raise TypeError("Expected an integer for request")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType3")
        if cls is ConfigInputLimitType3:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_3 = cls(
                per,
                request,
                pool,
            )
        else:
            config_input_limit_type_3 = cls(
                per=per,
                request=request,
                pool=pool,
            )

        return config_input_limit_type_3
