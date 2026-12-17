from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import to_standard_json

T = TypeVar("T", bound="PutAuthBody")


@_attrs_define(repr=False)
class PutAuthBody:
    """The `PUT /api/v1/admin/admin-auth` body: the replacement admin auth chain.

    Attributes:
        admin_auth (list[str]): The ordered admin auth module chain. An empty chain is refused.
    """

    admin_auth: list[str]

    def to_dict(self) -> dict[str, Any]:
        admin_auth = self.admin_auth

        field_dict: dict[str, Any] = {
            "admin_auth": admin_auth,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutAuthBody.from_dict requires a mapping")
        d = dict(src_dict)
        _admin_auth = d.pop("admin_auth")
        if not isinstance(_admin_auth, list):
            raise TypeError("Expected a list for admin_auth")
        if not all(isinstance(item, str) for item in _admin_auth):
            raise TypeError("Invalid list element for admin_auth")
        admin_auth = cast("list[str]", _admin_auth)

        if d:
            raise ValueError("Unexpected fields for PutAuthBody")
        put_auth_body = cls(
            admin_auth=admin_auth,
        )

        return put_auth_body
