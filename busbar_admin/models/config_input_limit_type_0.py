from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_0_per import ConfigInputLimitType0Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType0")


@_attrs_define(repr=False)
class ConfigInputLimitType0:
    """
    Attributes:
        per (ConfigInputLimitType0Per):
        requests (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType0Per

    requests: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")
        requests = self.requests

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "requests": requests,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType0.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType0Per(d.pop("per"))

        requests = d.pop("requests")
        if not isinstance(requests, int) or isinstance(requests, bool):
            raise TypeError("Expected an integer for requests")
        if requests < 0:
            raise ValueError("requests must be >= 0")
        if requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType0")
        if cls is ConfigInputLimitType0:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_0 = cls(
                per,
                requests,
                pool,
            )
        else:
            config_input_limit_type_0 = cls(
                per=per,
                requests=requests,
                pool=pool,
            )

        return config_input_limit_type_0
