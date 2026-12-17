from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AdminAuthView")


@_attrs_define(repr=False)
class AdminAuthView:
    """The admin-plane auth read (`GET /api/v1/admin/admin-auth`): which modules guard the ADMIN surface
    (distinct from the ingress `auth` chain). `modules` is the live `admin_auth` chain (the SAME
    resource `PUT /api/v1/admin/admin-auth` writes), so a read-after-write is coherent. An empty chain
    admits no one (`configured: false`); boot refuses `admin_auth: []`. Never a secret.

        Attributes:
            configured (bool): Whether an admin credential chain is configured. `false`: the empty chain (admits no one).
            default (bool): Whether the chain is the default one (`auth.admin_auth` absent): the operator credential
                when one is admitted, then `keys`.
            modules (list[str]): The active admin-plane guard module names, the `admin_auth` chain verbatim, reported in
                order. Empty only for the empty chain, which admits no one.
    """

    configured: bool

    default: bool

    modules: list[str]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured = self.configured

        default = self.default

        modules = self.modules

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["configured"] = configured
        field_dict["default"] = default
        field_dict["modules"] = modules

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AdminAuthView.from_dict requires a mapping")
        d = dict(src_dict)
        configured = d.pop("configured")
        if not isinstance(configured, bool):
            raise TypeError("Expected a boolean for configured")

        default = d.pop("default")
        if not isinstance(default, bool):
            raise TypeError("Expected a boolean for default")

        _modules = d.pop("modules")
        if not isinstance(_modules, list):
            raise TypeError("Expected a list for modules")
        if not all(isinstance(item, str) for item in _modules):
            raise TypeError("Invalid list element for modules")
        modules = cast("list[str]", _modules)

        if cls is AdminAuthView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            admin_auth_view = cls(
                configured,
                default,
                modules,
            )
        else:
            admin_auth_view = cls(
                configured=configured,
                default=default,
                modules=modules,
            )

        if d or cls is not AdminAuthView:
            admin_auth_view.additional_properties = d
        return admin_auth_view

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
