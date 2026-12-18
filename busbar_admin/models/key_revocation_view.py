from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="KeyRevocationView")


@_attrs_define(repr=False)
class KeyRevocationView:
    """`KeyView.revocation`.

    Attributes:
        at (int): Unix seconds.
        reason (str):
    """

    at: int

    reason: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.at, int) or isinstance(self.at, bool):
            raise TypeError("Expected an integer for at")
        if self.at < 0:
            raise ValueError("at must be >= 0")
        if self.at > 18446744073709551615:
            raise ValueError("at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.at, int) or isinstance(self.at, bool):
            raise TypeError("Expected an integer for at")
        if self.at < 0:
            raise ValueError("at must be >= 0")
        if self.at > 18446744073709551615:
            raise ValueError("at must be <= 18446744073709551615")
        at = self.at

        reason = self.reason

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["at"] = at
        field_dict["reason"] = reason

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyRevocationView.from_dict requires a mapping")
        d = dict(src_dict)
        at = d.pop("at")
        if not isinstance(at, int) or isinstance(at, bool):
            raise TypeError("Expected an integer for at")
        if at < 0:
            raise ValueError("at must be >= 0")
        if at > 18446744073709551615:
            raise ValueError("at must be <= 18446744073709551615")

        reason = d.pop("reason")
        if not isinstance(reason, str):
            raise TypeError("Expected a string for reason")

        if cls is KeyRevocationView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_revocation_view = cls(
                at,
                reason,
            )
        else:
            key_revocation_view = cls(
                at=at,
                reason=reason,
            )

        if d or cls is not KeyRevocationView:
            key_revocation_view.additional_properties = d
        return key_revocation_view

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
