from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="TrustStanding")


@_attrs_define(repr=False)
class TrustStanding:
    """
    Attributes:
        attached (bool):
        snapshot_generation (str): The trust registry generation standing re-checks compare against (equal to
            `generation`).
    """

    attached: bool

    snapshot_generation: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attached = self.attached

        snapshot_generation = self.snapshot_generation

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["attached"] = attached
        field_dict["snapshot_generation"] = snapshot_generation

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("TrustStanding.from_dict requires a mapping")
        d = dict(src_dict)
        attached = d.pop("attached")
        if not isinstance(attached, bool):
            raise TypeError("Expected a boolean for attached")

        snapshot_generation = d.pop("snapshot_generation")
        if not isinstance(snapshot_generation, str):
            raise TypeError("Expected a string for snapshot_generation")

        if cls is TrustStanding:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            trust_standing = cls(
                attached,
                snapshot_generation,
            )
        else:
            trust_standing = cls(
                attached=attached,
                snapshot_generation=snapshot_generation,
            )

        if d or cls is not TrustStanding:
            trust_standing.additional_properties = d
        return trust_standing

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
