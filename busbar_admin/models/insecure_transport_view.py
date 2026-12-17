from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="InsecureTransportView")


@_attrs_define(repr=False)
class InsecureTransportView:
    """An operator's insecure-transport acceptance: the accepted words and the stated reason.

    Attributes:
        accept (list[str]): `plaintext` and/or `unverified_tls`.
        reason (str):
    """

    accept: list[str]

    reason: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accept = self.accept

        reason = self.reason

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["accept"] = accept
        field_dict["reason"] = reason

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InsecureTransportView.from_dict requires a mapping")
        d = dict(src_dict)
        _accept = d.pop("accept")
        if not isinstance(_accept, list):
            raise TypeError("Expected a list for accept")
        if not all(isinstance(item, str) for item in _accept):
            raise TypeError("Invalid list element for accept")
        accept = cast("list[str]", _accept)

        reason = d.pop("reason")
        if not isinstance(reason, str):
            raise TypeError("Expected a string for reason")

        if cls is InsecureTransportView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            insecure_transport_view = cls(
                accept,
                reason,
            )
        else:
            insecure_transport_view = cls(
                accept=accept,
                reason=reason,
            )

        if d or cls is not InsecureTransportView:
            insecure_transport_view.additional_properties = d
        return insecure_transport_view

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
