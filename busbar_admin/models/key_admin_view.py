from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="KeyAdminView")


@_attrs_define(repr=False)
class KeyAdminView:
    """`KeyView.admin`: the grant that makes a key an admin credential.

    Attributes:
        scope (str): `read-only` or `full`: the ceiling of every verb the key holds.
        verbs (list[str]): The verbs held by name; empty when `verbs_all`.
        verbs_all (bool): Whether the key holds every verb within `scope`.
    """

    scope: str

    verbs: list[str]

    verbs_all: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        verbs = self.verbs

        verbs_all = self.verbs_all

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["scope"] = scope
        field_dict["verbs"] = verbs
        field_dict["verbs_all"] = verbs_all

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyAdminView.from_dict requires a mapping")
        d = dict(src_dict)
        scope = d.pop("scope")
        if not isinstance(scope, str):
            raise TypeError("Expected a string for scope")

        _verbs = d.pop("verbs")
        if not isinstance(_verbs, list):
            raise TypeError("Expected a list for verbs")
        if not all(isinstance(item, str) for item in _verbs):
            raise TypeError("Invalid list element for verbs")
        verbs = cast("list[str]", _verbs)

        verbs_all = d.pop("verbs_all")
        if not isinstance(verbs_all, bool):
            raise TypeError("Expected a boolean for verbs_all")

        if cls is KeyAdminView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_admin_view = cls(
                scope,
                verbs,
                verbs_all,
            )
        else:
            key_admin_view = cls(
                scope=scope,
                verbs=verbs,
                verbs_all=verbs_all,
            )

        if d or cls is not KeyAdminView:
            key_admin_view.additional_properties = d
        return key_admin_view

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
