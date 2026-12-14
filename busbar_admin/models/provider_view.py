from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProviderView")


@_attrs_define(repr=False)
class ProviderView:
    """A provider in the topology read (`GET /api/v1/admin/providers`): the provider name + how many member
    lanes route through it.

        Attributes:
            member_count (int):
            provider (str):
    """

    member_count: int

    provider: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        member_count = self.member_count

        provider = self.provider

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["member_count"] = member_count
        field_dict["provider"] = provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ProviderView.from_dict requires a mapping")
        d = dict(src_dict)
        member_count = d.pop("member_count")
        if not isinstance(member_count, int) or isinstance(member_count, bool):
            raise TypeError("Expected an integer for member_count")

        provider = d.pop("provider")
        if not isinstance(provider, str):
            raise TypeError("Expected a string for provider")

        if cls is ProviderView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            provider_view = cls(
                member_count,
                provider,
            )
        else:
            provider_view = cls(
                member_count=member_count,
                provider=provider,
            )

        if d or cls is not ProviderView:
            provider_view.additional_properties = d
        return provider_view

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
