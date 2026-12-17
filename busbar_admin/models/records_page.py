from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.records_source import RecordsSource
    from ..models.unit_record import UnitRecord


T = TypeVar("T", bound="RecordsPage")


@_attrs_define(repr=False)
class RecordsPage:
    """`GET /records`: one page of the node's per-unit records, oldest first.

    Attributes:
        complete (bool): True when the page reached the node's newest sealed record.
        items (list[UnitRecord]): The records, oldest first.
        next_cursor (str): Always a string: the position after the last record scanned. Send it back to continue.
        source (RecordsSource): Who answered a `/records` read. Records are per node: the `core/process` view `nodes`
            lists every node.
    """

    complete: bool

    items: list[UnitRecord]

    next_cursor: str

    source: RecordsSource

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        complete = self.complete

        items = [items_item_data.to_dict() for items_item_data in self.items]

        next_cursor = self.next_cursor

        source = self.source.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["complete"] = complete
        field_dict["items"] = items
        field_dict["next_cursor"] = next_cursor
        field_dict["source"] = source

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RecordsPage.from_dict requires a mapping")
        d = dict(src_dict)
        complete = d.pop("complete")
        if not isinstance(complete, bool):
            raise TypeError("Expected a boolean for complete")

        _items = d.pop("items")
        if not isinstance(_items, list):
            raise TypeError("Expected a list for items")
        items = [UnitRecord.from_dict(items_item_data) for items_item_data in _items]

        next_cursor = d.pop("next_cursor")
        if not isinstance(next_cursor, str):
            raise TypeError("Expected a string for next_cursor")

        source = RecordsSource.from_dict(d.pop("source"))

        if cls is RecordsPage:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            records_page = cls(
                complete,
                items,
                next_cursor,
                source,
            )
        else:
            records_page = cls(
                complete=complete,
                items=items,
                next_cursor=next_cursor,
                source=source,
            )

        if d or cls is not RecordsPage:
            records_page.additional_properties = d
        return records_page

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
from ..models.records_source import RecordsSource
from ..models.unit_record import UnitRecord
