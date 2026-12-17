from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AuditRetentionView")


def _parse_durable_from(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for durable_from")
    return cast("None | str", data)


def _parse_ring_from(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for ring_from")
    return cast("None | str", data)


def _parse_ring_to(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for ring_to")
    return cast("None | str", data)


@_attrs_define(repr=False)
class AuditRetentionView:
    """
    Attributes:
        durable_from (None | str): Unknown: the Store does not expose an audit retention floor.
        durable_from_known (bool):
        ring_from (None | str):
        ring_to (None | str):
    """

    durable_from: None | str

    durable_from_known: bool

    ring_from: None | str

    ring_to: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        durable_from: None | str
        durable_from = self.durable_from

        durable_from_known = self.durable_from_known

        ring_from: None | str
        ring_from = self.ring_from

        ring_to: None | str
        ring_to = self.ring_to

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["durable_from"] = durable_from
        field_dict["durable_from_known"] = durable_from_known
        field_dict["ring_from"] = ring_from
        field_dict["ring_to"] = ring_to

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditRetentionView.from_dict requires a mapping")
        d = dict(src_dict)

        durable_from = _parse_durable_from(d.pop("durable_from"))

        durable_from_known = d.pop("durable_from_known")
        if not isinstance(durable_from_known, bool):
            raise TypeError("Expected a boolean for durable_from_known")

        ring_from = _parse_ring_from(d.pop("ring_from"))

        ring_to = _parse_ring_to(d.pop("ring_to"))

        if cls is AuditRetentionView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_retention_view = cls(
                durable_from,
                durable_from_known,
                ring_from,
                ring_to,
            )
        else:
            audit_retention_view = cls(
                durable_from=durable_from,
                durable_from_known=durable_from_known,
                ring_from=ring_from,
                ring_to=ring_to,
            )

        if d or cls is not AuditRetentionView:
            audit_retention_view.additional_properties = d
        return audit_retention_view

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
