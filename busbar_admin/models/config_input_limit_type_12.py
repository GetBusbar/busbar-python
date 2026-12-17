from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_12_per import ConfigInputLimitType12Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType12")


@_attrs_define(repr=False)
class ConfigInputLimitType12:
    """
    Attributes:
        per (ConfigInputLimitType12Per):
        web_fetch_requests (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType12Per

    web_fetch_requests: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.web_fetch_requests, int) or isinstance(self.web_fetch_requests, bool):
            raise TypeError("Expected an integer for web_fetch_requests")
        if self.web_fetch_requests < 0:
            raise ValueError("web_fetch_requests must be >= 0")
        if self.web_fetch_requests > 18446744073709551615:
            raise ValueError("web_fetch_requests must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.web_fetch_requests, int) or isinstance(self.web_fetch_requests, bool):
            raise TypeError("Expected an integer for web_fetch_requests")
        if self.web_fetch_requests < 0:
            raise ValueError("web_fetch_requests must be >= 0")
        if self.web_fetch_requests > 18446744073709551615:
            raise ValueError("web_fetch_requests must be <= 18446744073709551615")
        web_fetch_requests = self.web_fetch_requests

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "web_fetch_requests": web_fetch_requests,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType12.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType12Per(d.pop("per"))

        web_fetch_requests = d.pop("web_fetch_requests")
        if not isinstance(web_fetch_requests, int) or isinstance(web_fetch_requests, bool):
            raise TypeError("Expected an integer for web_fetch_requests")
        if web_fetch_requests < 0:
            raise ValueError("web_fetch_requests must be >= 0")
        if web_fetch_requests > 18446744073709551615:
            raise ValueError("web_fetch_requests must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType12")
        if cls is ConfigInputLimitType12:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_12 = cls(
                per,
                web_fetch_requests,
                pool,
            )
        else:
            config_input_limit_type_12 = cls(
                per=per,
                web_fetch_requests=web_fetch_requests,
                pool=pool,
            )

        return config_input_limit_type_12
