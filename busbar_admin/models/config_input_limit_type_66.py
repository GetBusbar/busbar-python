from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.config_input_limit_type_66_of import ConfigInputLimitType66Of
from ..models.config_input_limit_type_66_on_exhaust import ConfigInputLimitType66OnExhaust
from ..models.config_input_limit_type_66_per import ConfigInputLimitType66Per
from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="ConfigInputLimitType66")


@_attrs_define(repr=False)
class ConfigInputLimitType66:
    """
    Attributes:
        budget (int):
        per (ConfigInputLimitType66Per):
        downgrade_to (str | Unset):
        of (ConfigInputLimitType66Of | Unset):
        on_exhaust (ConfigInputLimitType66OnExhaust | Unset):
        on_exhaustion (Literal['finish'] | Unset):
        pool (str | Unset):
    """

    budget: int

    per: ConfigInputLimitType66Per

    downgrade_to: str | Unset = UNSET

    of: ConfigInputLimitType66Of | Unset = UNSET

    on_exhaust: ConfigInputLimitType66OnExhaust | Unset = UNSET

    on_exhaustion: Literal["finish"] | Unset = UNSET

    pool: str | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.budget, int) or isinstance(self.budget, bool):
            raise TypeError("Expected an integer for budget")
        if self.budget < 0:
            raise ValueError("budget must be >= 0")
        if self.budget > 18446744073709551615:
            raise ValueError("budget must be <= 18446744073709551615")
        if self.on_exhaustion != "finish" and not isinstance(self.on_exhaustion, Unset):
            raise ValueError("on_exhaustion must match const 'finish'")
        self._validate_downgrade()

    def _validate_downgrade(self) -> None:
        if self.on_exhaust == "downgrade":
            if isinstance(self.pool, Unset) or isinstance(self.downgrade_to, Unset):
                raise ValueError("on_exhaust='downgrade' requires pool and downgrade_to")
        elif not isinstance(self.downgrade_to, Unset):
            raise ValueError("downgrade_to requires on_exhaust='downgrade'")

    def to_dict(self) -> dict[str, Any]:
        self._validate_downgrade()
        if not isinstance(self.budget, int) or isinstance(self.budget, bool):
            raise TypeError("Expected an integer for budget")
        if self.budget < 0:
            raise ValueError("budget must be >= 0")
        if self.budget > 18446744073709551615:
            raise ValueError("budget must be <= 18446744073709551615")
        budget = self.budget

        per = self.per.value

        downgrade_to = self.downgrade_to

        of: str | Unset = UNSET
        if not isinstance(self.of, Unset):
            of = self.of.value

        on_exhaust: str | Unset = UNSET
        if not isinstance(self.on_exhaust, Unset):
            on_exhaust = self.on_exhaust.value

        if self.on_exhaustion != "finish" and not isinstance(self.on_exhaustion, Unset):
            raise ValueError("on_exhaustion must match const 'finish'")
        on_exhaustion = self.on_exhaustion

        pool = self.pool

        field_dict: dict[str, Any] = {
            "budget": budget,
            "per": per,
        }
        if not isinstance(downgrade_to, Unset):
            field_dict["downgrade_to"] = downgrade_to
        if not isinstance(of, Unset):
            field_dict["of"] = of
        if not isinstance(on_exhaust, Unset):
            field_dict["on_exhaust"] = on_exhaust
        if not isinstance(on_exhaustion, Unset):
            field_dict["on_exhaustion"] = on_exhaustion
        if not isinstance(pool, Unset):
            field_dict["pool"] = pool

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputLimitType66.from_dict requires a mapping")
        d = dict(src_dict)
        budget = d.pop("budget")
        if not isinstance(budget, int) or isinstance(budget, bool):
            raise TypeError("Expected an integer for budget")
        if budget < 0:
            raise ValueError("budget must be >= 0")
        if budget > 18446744073709551615:
            raise ValueError("budget must be <= 18446744073709551615")

        per = ConfigInputLimitType66Per(d.pop("per"))

        downgrade_to = d.pop("downgrade_to", UNSET)
        if not isinstance(downgrade_to, Unset) and (not isinstance(downgrade_to, str)):
            raise TypeError("Expected a string for downgrade_to")

        _of = d.pop("of", UNSET)
        of: ConfigInputLimitType66Of | Unset
        if isinstance(_of, Unset):
            of = UNSET
        else:
            of = ConfigInputLimitType66Of(_of)

        _on_exhaust = d.pop("on_exhaust", UNSET)
        on_exhaust: ConfigInputLimitType66OnExhaust | Unset
        if isinstance(_on_exhaust, Unset):
            on_exhaust = UNSET
        else:
            on_exhaust = ConfigInputLimitType66OnExhaust(_on_exhaust)

        on_exhaustion = cast("Literal['finish'] | Unset", d.pop("on_exhaustion", UNSET))
        if on_exhaustion != "finish" and not isinstance(on_exhaustion, Unset):
            raise ValueError("on_exhaustion must match const 'finish'")

        pool = d.pop("pool", UNSET)
        if not isinstance(pool, Unset) and (not isinstance(pool, str)):
            raise TypeError("Expected a string for pool")

        if d:
            raise ValueError("Unexpected fields for ConfigInputLimitType66")
        if cls is ConfigInputLimitType66:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_limit_type_66 = cls(
                budget,
                per,
                downgrade_to,
                of,
                on_exhaust,
                on_exhaustion,
                pool,
            )
        else:
            config_input_limit_type_66 = cls(
                budget=budget,
                per=per,
                downgrade_to=downgrade_to,
                of=of,
                on_exhaust=on_exhaust,
                on_exhaustion=on_exhaustion,
                pool=pool,
            )

        return config_input_limit_type_66
