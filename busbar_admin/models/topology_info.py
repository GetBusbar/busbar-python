from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TopologyInfo")


@_attrs_define(repr=False)
class TopologyInfo:
    """Pool/model/provider counts (`InfoView.topology`).

    Attributes:
        pools (int):
        models (int):
        providers (int):
    """

    pools: int

    models: int

    providers: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pools = self.pools

        models = self.models

        providers = self.providers

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["pools"] = pools
        field_dict["models"] = models
        field_dict["providers"] = providers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("TopologyInfo.from_dict requires a mapping")
        d = dict(src_dict)
        pools = d.pop("pools")

        models = d.pop("models")

        providers = d.pop("providers")

        if cls is TopologyInfo:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            topology_info = cls(
                pools,
                models,
                providers,
            )
        else:
            topology_info = cls(
                pools=pools,
                models=models,
                providers=providers,
            )

        if d or cls is not TopologyInfo:
            topology_info.additional_properties = d
        return topology_info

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
