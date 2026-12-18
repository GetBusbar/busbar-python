from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitAttempt")


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


def _parse_us(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for us")
    return cast("int | None", data)


@_attrs_define(repr=False)
class UnitAttempt:
    """One attempt.

    Attributes:
        n (int): Its position, from 1.
        outcome (str): `ok`, `failover`, `failed` or `cancelled`.
        reason (None | str): Why it did not answer; null when it did.
        target (str): The lane it was made at.
        us (int | None): Its duration in microseconds, under hot-path tracing only.
    """

    n: int

    outcome: str

    reason: None | str

    target: str

    us: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.n, int) or isinstance(self.n, bool):
            raise TypeError("Expected an integer for n")
        if self.n < 0:
            raise ValueError("n must be >= 0")
        if self.n > 4294967295:
            raise ValueError("n must be <= 4294967295")
        if self.us is not None:
            if not isinstance(self.us, int) or isinstance(self.us, bool):
                raise TypeError("Expected an integer for us")
            if self.us < 0:
                raise ValueError("us must be >= 0")
            if self.us > 18446744073709551615:
                raise ValueError("us must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.n, int) or isinstance(self.n, bool):
            raise TypeError("Expected an integer for n")
        if self.n < 0:
            raise ValueError("n must be >= 0")
        if self.n > 4294967295:
            raise ValueError("n must be <= 4294967295")
        n = self.n

        outcome = self.outcome

        reason: None | str
        reason = self.reason

        target = self.target

        if self.us is not None:
            if not isinstance(self.us, int) or isinstance(self.us, bool):
                raise TypeError("Expected an integer for us")
            if self.us < 0:
                raise ValueError("us must be >= 0")
            if self.us > 18446744073709551615:
                raise ValueError("us must be <= 18446744073709551615")
        us: int | None
        us = self.us

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["n"] = n
        field_dict["outcome"] = outcome
        field_dict["reason"] = reason
        field_dict["target"] = target
        field_dict["us"] = us

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitAttempt.from_dict requires a mapping")
        d = dict(src_dict)
        n = d.pop("n")
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("Expected an integer for n")
        if n < 0:
            raise ValueError("n must be >= 0")
        if n > 4294967295:
            raise ValueError("n must be <= 4294967295")

        outcome = d.pop("outcome")
        if not isinstance(outcome, str):
            raise TypeError("Expected a string for outcome")

        reason = _parse_reason(d.pop("reason"))

        target = d.pop("target")
        if not isinstance(target, str):
            raise TypeError("Expected a string for target")

        us = _parse_us(d.pop("us"))

        if us is not None:
            if not isinstance(us, int) or isinstance(us, bool):
                raise TypeError("Expected an integer for us")
            if us < 0:
                raise ValueError("us must be >= 0")
            if us > 18446744073709551615:
                raise ValueError("us must be <= 18446744073709551615")

        if cls is UnitAttempt:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_attempt = cls(
                n,
                outcome,
                reason,
                target,
                us,
            )
        else:
            unit_attempt = cls(
                n=n,
                outcome=outcome,
                reason=reason,
                target=target,
                us=us,
            )

        if d or cls is not UnitAttempt:
            unit_attempt.additional_properties = d
        return unit_attempt

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
