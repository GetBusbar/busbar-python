from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.view_page_fields_item import ViewPageFieldsItem


T = TypeVar("T", bound="ViewPage")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
    return cast("None | str", data)


@_attrs_define(repr=False)
class ViewPage:
    """
    Attributes:
        as_of (int): Unix milliseconds
        fields (list[ViewPageFieldsItem]):
        next_cursor (None | str):
        rows (list[list[Any]]):
    """

    as_of: int

    fields: list[ViewPageFieldsItem]

    next_cursor: None | str

    rows: list[list[Any]]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        as_of = self.as_of

        fields = [fields_item_data.to_dict() for fields_item_data in self.fields]

        next_cursor: None | str
        next_cursor = self.next_cursor

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data

            rows.append(rows_item)

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["as_of"] = as_of
        field_dict["fields"] = fields
        field_dict["next_cursor"] = next_cursor
        field_dict["rows"] = rows

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ViewPage.from_dict requires a mapping")
        d = dict(src_dict)
        as_of = d.pop("as_of")
        if not isinstance(as_of, int) or isinstance(as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if as_of < 0:
            raise ValueError("as_of must be >= 0")

        _fields = d.pop("fields")
        if not isinstance(_fields, list):
            raise TypeError("Expected a list for fields")
        fields = [ViewPageFieldsItem.from_dict(fields_item_data) for fields_item_data in _fields]

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        _rows = d.pop("rows")
        if not isinstance(_rows, list):
            raise TypeError("Expected a list for rows")
        rows = []
        for rows_item_data in _rows:
            _rows_item = rows_item_data
            if not isinstance(_rows_item, list):
                raise TypeError("Expected a list for rows_item")
            rows_item = cast("list[Any]", _rows_item)

            rows.append(rows_item)

        if cls is ViewPage:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            view_page = cls(
                as_of,
                fields,
                next_cursor,
                rows,
            )
        else:
            view_page = cls(
                as_of=as_of,
                fields=fields,
                next_cursor=next_cursor,
                rows=rows,
            )

        if d or cls is not ViewPage:
            view_page.additional_properties = d
        return view_page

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
from ..models.view_page_fields_item import ViewPageFieldsItem
