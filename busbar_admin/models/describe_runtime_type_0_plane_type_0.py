from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.describe_runtime_type_0_plane_type_0_data_routes_item import (
        DescribeRuntimeType0PlaneType0DataRoutesItem,
    )
    from ..models.describe_runtime_type_0_plane_type_0_facts import DescribeRuntimeType0PlaneType0Facts
    from ..models.describe_runtime_type_0_plane_type_0_last_refresh_type_0 import (
        DescribeRuntimeType0PlaneType0LastRefreshType0,
    )
    from ..models.describe_runtime_type_0_plane_type_0_routes_item import DescribeRuntimeType0PlaneType0RoutesItem


T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0")


def _parse_last_refresh(data: object) -> DescribeRuntimeType0PlaneType0LastRefreshType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            last_refresh_type_0 = DescribeRuntimeType0PlaneType0LastRefreshType0.from_dict(data)

            return last_refresh_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for last_refresh") from _last_err
    raise ValueError("Invalid value for last_refresh")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0:
    """A plane instance: what core holds about it; null on any other instance

    Attributes:
        data_routes (list[DescribeRuntimeType0PlaneType0DataRoutesItem]): The data and upgrade routes it declares for
            the data listeners: the route id, its surface, the methods it declares, its path pattern as declared and the
            auth classes it runs under; empty when no seat of the instance is served
        facts (DescribeRuntimeType0PlaneType0Facts): The plane's declaration
        last_refresh (DescribeRuntimeType0PlaneType0LastRefreshType0 | None): Its last provider-catalog refresh report;
            null before one
        routes (list[DescribeRuntimeType0PlaneType0RoutesItem]): The ROUTE_ADMIN routes its seats mount: the route id,
            the path under the admin mount and the methods its mask admits
    """

    data_routes: list[DescribeRuntimeType0PlaneType0DataRoutesItem]

    facts: DescribeRuntimeType0PlaneType0Facts

    last_refresh: DescribeRuntimeType0PlaneType0LastRefreshType0 | None

    routes: list[DescribeRuntimeType0PlaneType0RoutesItem]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_routes = [data_routes_item_data.to_dict() for data_routes_item_data in self.data_routes]

        facts = self.facts.to_dict()

        last_refresh: dict[str, Any] | None
        if isinstance(self.last_refresh, DescribeRuntimeType0PlaneType0LastRefreshType0):
            last_refresh = self.last_refresh.to_dict()
        else:
            last_refresh = self.last_refresh

        routes = [routes_item_data.to_dict() for routes_item_data in self.routes]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["data_routes"] = data_routes
        field_dict["facts"] = facts
        field_dict["last_refresh"] = last_refresh
        field_dict["routes"] = routes

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0.from_dict requires a mapping")
        d = dict(src_dict)
        _data_routes = d.pop("data_routes")
        if not isinstance(_data_routes, list):
            raise TypeError("Expected a list for data_routes")
        data_routes = [
            DescribeRuntimeType0PlaneType0DataRoutesItem.from_dict(data_routes_item_data)
            for data_routes_item_data in _data_routes
        ]

        facts = DescribeRuntimeType0PlaneType0Facts.from_dict(d.pop("facts"))

        last_refresh = _parse_last_refresh(d.pop("last_refresh"))

        _routes = d.pop("routes")
        if not isinstance(_routes, list):
            raise TypeError("Expected a list for routes")
        routes = [DescribeRuntimeType0PlaneType0RoutesItem.from_dict(routes_item_data) for routes_item_data in _routes]

        if cls is DescribeRuntimeType0PlaneType0:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0 = cls(
                data_routes,
                facts,
                last_refresh,
                routes,
            )
        else:
            describe_runtime_type_0_plane_type_0 = cls(
                data_routes=data_routes,
                facts=facts,
                last_refresh=last_refresh,
                routes=routes,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0:
            describe_runtime_type_0_plane_type_0.additional_properties = d
        return describe_runtime_type_0_plane_type_0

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.describe_runtime_type_0_plane_type_0_data_routes_item import DescribeRuntimeType0PlaneType0DataRoutesItem
from ..models.describe_runtime_type_0_plane_type_0_facts import DescribeRuntimeType0PlaneType0Facts
from ..models.describe_runtime_type_0_plane_type_0_last_refresh_type_0 import (
    DescribeRuntimeType0PlaneType0LastRefreshType0,
)
from ..models.describe_runtime_type_0_plane_type_0_routes_item import DescribeRuntimeType0PlaneType0RoutesItem
