from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.config_input_limit_type_65_per import ConfigInputLimitType65Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType65")


@_attrs_define(repr=False)
class ConfigInputLimitType65:
    """
    Attributes:
        per (ConfigInputLimitType65Per):
        tasks (int):
        pool (str | Unset):
    """

    per: ConfigInputLimitType65Per

    tasks: int

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.tasks, int) or isinstance(self.tasks, bool):
            raise TypeError("Expected an integer for tasks")
        if self.tasks < 0:
            raise ValueError("tasks must be >= 0")
        if self.tasks > 18446744073709551615:
            raise ValueError("tasks must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        per = self.per.value

        if not isinstance(self.tasks, int) or isinstance(self.tasks, bool):
            raise TypeError("Expected an integer for tasks")
        if self.tasks < 0:
            raise ValueError("tasks must be >= 0")
        if self.tasks > 18446744073709551615:
            raise ValueError("tasks must be <= 18446744073709551615")
        tasks = self.tasks

        pool = self.pool

        field_dict: dict[str, Any] = {
            "per": per,
            "tasks": tasks,
        }
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType65.from_dict requires a mapping")
        d = dict(src_dict)
        per = ConfigInputLimitType65Per(d.pop("per"))

        tasks = d.pop("tasks")
        if not isinstance(tasks, int) or isinstance(tasks, bool):
            raise TypeError("Expected an integer for tasks")
        if tasks < 0:
            raise ValueError("tasks must be >= 0")
        if tasks > 18446744073709551615:
            raise ValueError("tasks must be <= 18446744073709551615")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType65")
        if cls is ConfigInputLimitType65:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_65 = cls(
                per,
                tasks,
                pool,
            )
        else:
            config_input_limit_type_65 = cls(
                per=per,
                tasks=tasks,
                pool=pool,
            )

        return config_input_limit_type_65
