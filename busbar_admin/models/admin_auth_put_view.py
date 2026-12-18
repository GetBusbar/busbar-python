from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AdminAuthPutView")


@_attrs_define(repr=False)
class AdminAuthPutView:
    """`PUT /admin-auth`: the resource post-state (`{configured, modules}`, the same shape
    `GET /admin-auth` returns) plus apply metadata, so a client uses the PUT response as post-state.

        Attributes:
            applied (bool):
            config_version (int):
            configured (bool):
            modules (list[str]):
            note (str):
    """

    applied: bool

    config_version: int

    configured: bool

    modules: list[str]

    note: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        applied = self.applied

        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        config_version = self.config_version

        configured = self.configured

        modules = self.modules

        note = self.note

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["applied"] = applied
        field_dict["config_version"] = config_version
        field_dict["configured"] = configured
        field_dict["modules"] = modules
        field_dict["note"] = note

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AdminAuthPutView.from_dict requires a mapping")
        d = dict(src_dict)
        applied = d.pop("applied")
        if not isinstance(applied, bool):
            raise TypeError("Expected a boolean for applied")

        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        configured = d.pop("configured")
        if not isinstance(configured, bool):
            raise TypeError("Expected a boolean for configured")

        _modules = d.pop("modules")
        if not isinstance(_modules, list):
            raise TypeError("Expected a list for modules")
        if not all(isinstance(item, str) for item in _modules):
            raise TypeError("Invalid list element for modules")
        modules = cast("list[str]", _modules)

        note = d.pop("note")
        if not isinstance(note, str):
            raise TypeError("Expected a string for note")

        if cls is AdminAuthPutView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            admin_auth_put_view = cls(
                applied,
                config_version,
                configured,
                modules,
                note,
            )
        else:
            admin_auth_put_view = cls(
                applied=applied,
                config_version=config_version,
                configured=configured,
                modules=modules,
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
