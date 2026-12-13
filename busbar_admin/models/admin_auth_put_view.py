from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AdminAuthPutView")


@_attrs_define(repr=False)
class AdminAuthPutView:
    """`PUT /admin-auth`: the resource post-state (`{configured, modules}`, the same shape
    `GET /admin-auth` returns) plus apply metadata, so a client uses the PUT response as post-state.

        Attributes:
            configured (bool):
            modules (list[str]):
            applied (bool):
            config_version (int):
            note (str):
    """

    configured: bool

    modules: list[str]

    applied: bool

    config_version: int

    note: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured = self.configured

        modules = self.modules

        applied = self.applied

        config_version = self.config_version

        note = self.note

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["configured"] = configured
        field_dict["modules"] = modules
        field_dict["applied"] = applied
        field_dict["config_version"] = config_version
        field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AdminAuthPutView.from_dict requires a mapping")
        d = dict(src_dict)
        configured = d.pop("configured")

        modules = cast("list[str]", d.pop("modules"))

        applied = d.pop("applied")

        config_version = d.pop("config_version")

        note = d.pop("note")

        if cls is AdminAuthPutView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            admin_auth_put_view = cls(
                configured,
                modules,
                applied,
                config_version,
                note,
            )
        else:
            admin_auth_put_view = cls(
                configured=configured,
                modules=modules,
                applied=applied,
                config_version=config_version,
                note=note,
            )

        if d or cls is not AdminAuthPutView:
            admin_auth_put_view.additional_properties = d
        return admin_auth_put_view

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
