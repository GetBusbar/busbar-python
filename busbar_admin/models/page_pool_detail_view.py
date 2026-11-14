from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pool_detail_view import PoolDetailView


T = TypeVar("T", bound="PagePoolDetailView")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    return cast("None | str", data)


@_attrs_define(repr=False)
class PagePoolDetailView:
    """A cursor-paginated list envelope. `items` is this page; `next_cursor` is `Some` when more remain.
    Generic over the item view so every list endpoint shares one shape.

        Attributes:
            items (list[PoolDetailView]):
            next_cursor (None | str):
    """

    items: list[PoolDetailView]
    next_cursor: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = PoolDetailView.from_dict(items_item_data)

            items.append(items_item)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        if cls is PagePoolDetailView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            page_pool_detail_view = cls(
                items,
                next_cursor,
            )
        else:
            page_pool_detail_view = cls(
                items=items,
                next_cursor=next_cursor,
            )

        page_pool_detail_view.additional_properties = d
        return page_pool_detail_view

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
from ..models.pool_detail_view import PoolDetailView
