from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_11_per import ConfigInputLimitType11Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType11")


@_attrs_define(repr=False)
class ConfigInputLimitType11:
    """
    Attributes:
        classifications (int):
        per (ConfigInputLimitType11Per):
        pool (str | Unset):
    """

    classifications: int

    per: ConfigInputLimitType11Per

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.classifications, int) or isinstance(self.classifications, bool):
            raise TypeError("Expected an integer for classifications")
        if self.classifications < 0:
            raise ValueError("classifications must be >= 0")
        if self.classifications > 18446744073709551615:
            raise ValueError("classifications must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.classifications, int) or isinstance(self.classifications, bool):
            raise TypeError("Expected an integer for classifications")
        if self.classifications < 0:
            raise ValueError("classifications must be >= 0")
        if self.classifications > 18446744073709551615:
            raise ValueError("classifications must be <= 18446744073709551615")
        classifications = self.classifications

        per = self.per.value

        pool = self.pool

        field_dict: dict[str, Any] = {
            "classifications": classifications,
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
            raise TypeError("ConfigInputLimitType11.from_dict requires a mapping")
        d = dict(src_dict)
        classifications = d.pop("classifications")
        if not isinstance(classifications, int) or isinstance(classifications, bool):
            raise TypeError("Expected an integer for classifications")
        if classifications < 0:
            raise ValueError("classifications must be >= 0")
        if classifications > 18446744073709551615:
            raise ValueError("classifications must be <= 18446744073709551615")

        per = ConfigInputLimitType11Per(d.pop("per"))

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType11")
        if cls is ConfigInputLimitType11:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_11 = cls(
                classifications,
                per,
                pool,
            )
        else:
            config_input_limit_type_11 = cls(
                classifications=classifications,
                per=per,
                pool=pool,
            )

        return config_input_limit_type_11
