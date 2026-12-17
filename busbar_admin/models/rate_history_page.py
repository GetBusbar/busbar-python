from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.rate_history_entry import RateHistoryEntry


T = TypeVar("T", bound="RateHistoryPage")


def _parse_generation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for generation")
    return cast("None | str", data)


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
    return cast("None | str", data)


@_attrs_define(repr=False)
class RateHistoryPage:
    """`GET /ledger/rate-history`: one page of the dated rate-card history, in entry-key order.

    Attributes:
        generation (None | str): The store generation of the rate-card history this page was read at, as decimal text.
            It
            moves with every write to the history, by any node. Pages read at different generations
            were read from different histories: start again from the first page to see one.
        items (list[RateHistoryEntry]): The entries of this page, in key order: the order they were written in.
        next_cursor (None | str): The cursor for the next page, or null after the last entry.
    """

    generation: None | str

    items: list[RateHistoryEntry]

    next_cursor: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        generation: None | str
        generation = self.generation

        items = [items_item_data.to_dict() for items_item_data in self.items]

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["generation"] = generation
        field_dict["items"] = items
        field_dict["next_cursor"] = next_cursor

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryPage.from_dict requires a mapping")
        d = dict(src_dict)

        generation = _parse_generation(d.pop("generation"))

        _items = d.pop("items")
        if not isinstance(_items, list):
            raise TypeError("Expected a list for items")
        items = [RateHistoryEntry.from_dict(items_item_data) for items_item_data in _items]

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        if cls is RateHistoryPage:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_page = cls(
                generation,
                items,
                next_cursor,
            )
        else:
            rate_history_page = cls(
                generation=generation,
                items=items,
                next_cursor=next_cursor,
            )

        if d or cls is not RateHistoryPage:
            rate_history_page.additional_properties = d
        return rate_history_page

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
from ..models.rate_history_entry import RateHistoryEntry
