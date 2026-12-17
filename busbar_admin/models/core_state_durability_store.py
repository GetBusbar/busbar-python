from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CoreStateDurabilityStore")


@_attrs_define(repr=False)
class CoreStateDurabilityStore:
    """
    Attributes:
        persistence (bool): Whether configuration changes made through the admin API are kept in the Store and survive a
            restart; false when the configuration is locked and those changes are refused.
    """

    persistence: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        persistence = self.persistence

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["persistence"] = persistence

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreStateDurabilityStore.from_dict requires a mapping")
        d = dict(src_dict)
        persistence = d.pop("persistence")
        if not isinstance(persistence, bool):
            raise TypeError("Expected a boolean for persistence")

        core_state_durability_store = cls(
            persistence=persistence,
        )

        if d or cls is not CoreStateDurabilityStore:
            core_state_durability_store.additional_properties = d
        return core_state_durability_store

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
