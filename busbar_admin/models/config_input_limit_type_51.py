from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_51_per import ConfigInputLimitType51Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType51")


@_attrs_define(repr=False)
class ConfigInputLimitType51:
    """
    Attributes:
        per (ConfigInputLimitType51Per):
        per_request (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType51Per

    per_request: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.per_request, int) or isinstance(self.per_request, bool):
            raise TypeError("Expected an integer for per_request")
        if self.per_request < 0:
            raise ValueError("per_request must be >= 0")
        if self.per_request > 18446744073709551615:
            raise ValueError("per_request must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.per_request, int) or isinstance(self.per_request, bool):
            raise TypeError("Expected an integer for per_request")
        if self.per_request < 0:
            raise ValueError("per_request must be >= 0")
        if self.per_request > 18446744073709551615:
            raise ValueError("per_request must be <= 18446744073709551615")
        per_request = self.per_request

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "per_request": per_request,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType51.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType51Per(d.pop("per"))

        per_request = d.pop("per_request")
        if not isinstance(per_request, int) or isinstance(per_request, bool):
            raise TypeError("Expected an integer for per_request")
        if per_request < 0:
            raise ValueError("per_request must be >= 0")
        if per_request > 18446744073709551615:
            raise ValueError("per_request must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType51")
        if cls is ConfigInputLimitType51:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_51 = cls(
                per,
                per_request,
                pool,
            )
        else:
            config_input_limit_type_51 = cls(
                per=per,
                per_request=per_request,
                pool=pool,
            )

        return config_input_limit_type_51
