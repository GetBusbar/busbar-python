from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pool_member_status_view import PoolMemberStatusView


T = TypeVar("T", bound="PoolDetailView")


@_attrs_define(repr=False)
class PoolDetailView:
    """The LIVE per-pool detail read (`GET /api/v1/admin/pools/{name}`), the reliability/capacity dashboard
    data: each member's breaker state, concurrency headroom, in-flight
    count, latency EWMA, and success/error tallies, read from the SAME store signals the routing seam
    ranks on. No LLM content, no credentials.

        Attributes:
            name (str):
            members (list[PoolMemberStatusView]):
    """

    name: str
    members: list[PoolMemberStatusView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "members": members,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = PoolMemberStatusView.from_dict(members_item_data)

            members.append(members_item)

        if cls is PoolDetailView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            pool_detail_view = cls(
                name,
                members,
            )
        else:
            pool_detail_view = cls(
                name=name,
                members=members,
            )

        pool_detail_view.additional_properties = d
        return pool_detail_view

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
from ..models.pool_member_status_view import PoolMemberStatusView
