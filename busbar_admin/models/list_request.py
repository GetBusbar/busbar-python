from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListRequest")


@_attrs_define(repr=False)
class ListRequest:
    """The bounded observation request. The cursor belongs only to this surface.

    Attributes:
        limit (int | None | Unset):
        cursor (None | str | Unset):
    """

    limit: int | None | Unset = UNSET

    cursor: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        field_dict: dict[str, Any] = {}
        if not isinstance(limit, Unset):
            field_dict["limit"] = limit
        if not isinstance(cursor, Unset):
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ListRequest.from_dict requires a mapping")
        d = dict(src_dict)
        limit = cast("int | None | Unset", d.pop("limit", UNSET))

        cursor = cast("None | str | Unset", d.pop("cursor", UNSET))

        if d:
            raise ValueError("Unexpected fields for ListRequest")
        if cls is ListRequest:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            list_request = cls(
                limit,
                cursor,
            )
        else:
            list_request = cls(
                limit=limit,
                cursor=cursor,
            )

        return list_request
