from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LibraryCredentialViewType0")


@_attrs_define(repr=False)
class LibraryCredentialViewType0:
    """No instance and no reference stated in the entry.

    Attributes:
        binding (Literal['none']):
    """

    binding: Literal["none"]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding = self.binding

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["binding"] = binding

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LibraryCredentialViewType0.from_dict requires a mapping")
        d = dict(src_dict)
        binding = cast("Literal['none']", d.pop("binding"))
        if binding != "none":
            raise ValueError("binding must match const 'none'")

        library_credential_view_type_0 = cls(
            binding=binding,
        )

        if d or cls is not LibraryCredentialViewType0:
            library_credential_view_type_0.additional_properties = d
        return library_credential_view_type_0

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
