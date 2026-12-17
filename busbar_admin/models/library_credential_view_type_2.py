from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="LibraryCredentialViewType2")


@_attrs_define(repr=False)
class LibraryCredentialViewType2:
    """The entry's `auth` names this configured auth instance.

    Attributes:
        binding (Literal['instance']):
        instance (str):
    """

    binding: Literal["instance"]

    instance: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding = self.binding

        instance = self.instance

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["binding"] = binding
        field_dict["instance"] = instance

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LibraryCredentialViewType2.from_dict requires a mapping")
        d = dict(src_dict)
        binding = cast("Literal['instance']", d.pop("binding"))
        if binding != "instance":
            raise ValueError("binding must match const 'instance'")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        if cls is LibraryCredentialViewType2:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            library_credential_view_type_2 = cls(
                binding,
                instance,
            )
        else:
            library_credential_view_type_2 = cls(
                binding=binding,
                instance=instance,
            )

        if d or cls is not LibraryCredentialViewType2:
            library_credential_view_type_2.additional_properties = d
        return library_credential_view_type_2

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
