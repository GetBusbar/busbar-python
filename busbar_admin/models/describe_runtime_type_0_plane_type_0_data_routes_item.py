from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0DataRoutesItem")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0DataRoutesItem:
    """
    Attributes:
        auth (list[str]):
        methods (list[str]):
        path (str):
        route (int):
        surface (str):
    """

    auth: list[str]

    methods: list[str]

    path: str

    route: int

    surface: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.route, int) or isinstance(self.route, bool):
            raise TypeError("Expected an integer for route")
        if self.route < 0:
            raise ValueError("route must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        auth = self.auth

        methods = self.methods

        path = self.path

        if not isinstance(self.route, int) or isinstance(self.route, bool):
            raise TypeError("Expected an integer for route")
        if self.route < 0:
            raise ValueError("route must be >= 0")
        route = self.route

        surface = self.surface

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["auth"] = auth
        field_dict["methods"] = methods
        field_dict["path"] = path
        field_dict["route"] = route
        field_dict["surface"] = surface

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0DataRoutesItem.from_dict requires a mapping")
        d = dict(src_dict)
        _auth = d.pop("auth")
        if not isinstance(_auth, list):
            raise TypeError("Expected a list for auth")
        if not all(isinstance(item, str) for item in _auth):
            raise TypeError("Invalid list element for auth")
        auth = cast("list[str]", _auth)

        _methods = d.pop("methods")
        if not isinstance(_methods, list):
            raise TypeError("Expected a list for methods")
        if not all(isinstance(item, str) for item in _methods):
            raise TypeError("Invalid list element for methods")
        methods = cast("list[str]", _methods)

        path = d.pop("path")
        if not isinstance(path, str):
            raise TypeError("Expected a string for path")

        route = d.pop("route")
        if not isinstance(route, int) or isinstance(route, bool):
            raise TypeError("Expected an integer for route")
        if route < 0:
            raise ValueError("route must be >= 0")

        surface = d.pop("surface")
        if not isinstance(surface, str):
            raise TypeError("Expected a string for surface")

        if cls is DescribeRuntimeType0PlaneType0DataRoutesItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0_data_routes_item = cls(
                auth,
                methods,
                path,
                route,
                surface,
            )
        else:
            describe_runtime_type_0_plane_type_0_data_routes_item = cls(
                auth=auth,
                methods=methods,
                path=path,
                route=route,
                surface=surface,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0DataRoutesItem:
            describe_runtime_type_0_plane_type_0_data_routes_item.additional_properties = d
        return describe_runtime_type_0_plane_type_0_data_routes_item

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
