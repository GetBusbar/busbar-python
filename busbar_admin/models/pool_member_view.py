from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PoolMemberView")


@_attrs_define(repr=False)
class PoolMemberView:
    """One member of a pool: the model it targets and its SWRR weight.

    Attributes:
        model (str):
        weight (int):
    """

    model: str

    weight: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        weight = self.weight

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["model"] = model
        field_dict["weight"] = weight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PoolMemberView.from_dict requires a mapping")
        d = dict(src_dict)
        model = d.pop("model")

        weight = d.pop("weight")

        if cls is PoolMemberView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            pool_member_view = cls(
                model,
                weight,
            )
        else:
            pool_member_view = cls(
                model=model,
                weight=weight,
            )

        if d or cls is not PoolMemberView:
            pool_member_view.additional_properties = d
        return pool_member_view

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
