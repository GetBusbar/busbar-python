from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitDelivery")


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


@_attrs_define(repr=False)
class UnitDelivery:
    """How a unit's answer reached its caller.

    Attributes:
        body_bytes (int): The body bytes made for the answer, HTTP framing excluded.
        reason (None | str): Null when `whole`; else `caller_gone`, `deadline`, `cancelled`, `protocol`,
            `transport_fault` or `shutdown`.
        state (str): `whole`, `part` or `none`: whether every byte made for the answer, through its end, was
            accepted on the caller's connection.
    """

    body_bytes: int

    reason: None | str

    state: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.body_bytes, int) or isinstance(self.body_bytes, bool):
            raise TypeError("Expected an integer for body_bytes")
        if self.body_bytes < 0:
            raise ValueError("body_bytes must be >= 0")
        if self.body_bytes > 18446744073709551615:
            raise ValueError("body_bytes must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.body_bytes, int) or isinstance(self.body_bytes, bool):
            raise TypeError("Expected an integer for body_bytes")
        if self.body_bytes < 0:
            raise ValueError("body_bytes must be >= 0")
        if self.body_bytes > 18446744073709551615:
            raise ValueError("body_bytes must be <= 18446744073709551615")
        body_bytes = self.body_bytes

        reason: None | str
        reason = self.reason

        state = self.state

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["body_bytes"] = body_bytes
        field_dict["reason"] = reason
        field_dict["state"] = state

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitDelivery.from_dict requires a mapping")
        d = dict(src_dict)
        body_bytes = d.pop("body_bytes")
        if not isinstance(body_bytes, int) or isinstance(body_bytes, bool):
            raise TypeError("Expected an integer for body_bytes")
        if body_bytes < 0:
            raise ValueError("body_bytes must be >= 0")
        if body_bytes > 18446744073709551615:
            raise ValueError("body_bytes must be <= 18446744073709551615")

        reason = _parse_reason(d.pop("reason"))

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        if cls is UnitDelivery:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_delivery = cls(
                body_bytes,
                reason,
                state,
            )
        else:
            unit_delivery = cls(
                body_bytes=body_bytes,
                reason=reason,
                state=state,
            )

        if d or cls is not UnitDelivery:
            unit_delivery.additional_properties = d
        return unit_delivery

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
