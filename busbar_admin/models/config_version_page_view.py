from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.config_version import ConfigVersion


T = TypeVar("T", bound="ConfigVersionPageView")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
    return cast("None | str", data)


@_attrs_define(repr=False)
class ConfigVersionPageView:
    """`GET /config/versions`: the cursor-paginated version-history envelope (`{items, next_cursor}`).

    Attributes:
        items (list[ConfigVersion]):
        next_cursor (None | str):
    """

    items: list[ConfigVersion]

    next_cursor: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = [items_item_data.to_dict() for items_item_data in self.items]

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["items"] = items
        field_dict["next_cursor"] = next_cursor

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigVersionPageView.from_dict requires a mapping")
        d = dict(src_dict)
        _items = d.pop("items")
        if not isinstance(_items, list):
            raise TypeError("Expected a list for items")
        items = [ConfigVersion.from_dict(items_item_data) for items_item_data in _items]

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        if cls is ConfigVersionPageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_version_page_view = cls(
                items,
                next_cursor,
            )
        else:
            config_version_page_view = cls(
                items=items,
                next_cursor=next_cursor,
            )

        if d or cls is not ConfigVersionPageView:
            config_version_page_view.additional_properties = d
        return config_version_page_view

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
from ..models.config_version import ConfigVersion
