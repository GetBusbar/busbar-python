from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.core_state_durability_store import CoreStateDurabilityStore


T = TypeVar("T", bound="CoreStateDurability")


@_attrs_define(repr=False)
class CoreStateDurability:
    """The core/durability instance's state.

    Attributes:
        store (CoreStateDurabilityStore):
    """

    store: CoreStateDurabilityStore

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        store = self.store.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["store"] = store

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreStateDurability.from_dict requires a mapping")
        d = dict(src_dict)
        store = CoreStateDurabilityStore.from_dict(d.pop("store"))

        core_state_durability = cls(
            store=store,
        )

        if d or cls is not CoreStateDurability:
            core_state_durability.additional_properties = d
        return core_state_durability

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.core_state_durability_store import CoreStateDurabilityStore
