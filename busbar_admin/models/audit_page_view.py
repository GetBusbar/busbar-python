from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_entry import AuditEntry


T = TypeVar("T", bound="AuditPageView")


@_attrs_define(repr=False)
class AuditPageView:
    """`GET /audit`: the cursor-paginated audit-log envelope (`{items, next_cursor}`, hand-rolled in the
    audit handler).

        Attributes:
            items (list[AuditEntry]):
            returned_from (None | str): Actual lowest/highest returned sequence, null for an empty page.
            returned_to (None | str):
            retained_from (None | str): Lowest/highest sequence in the unfiltered ring under the same lock as items.
            retained_to (None | str):
            retention_limit (str):
            semantics (str): `live_offset`: concurrent appends/evictions may duplicate or skip rows across pages.
            complete (bool): Always false: this live filtered inventory does not prove complete audit coverage.
            truncated (bool): More matching rows existed in this observation.
            next_cursor (None | str):
    """

    items: list[AuditEntry]

    returned_from: None | str | Unset

    returned_to: None | str | Unset

    retained_from: None | str | Unset

    retained_to: None | str | Unset

    retention_limit: str | Unset

    semantics: str | Unset

    complete: bool | Unset

    truncated: bool | Unset

    next_cursor: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = [items_item_data.to_dict() for items_item_data in self.items]

        if isinstance(self.returned_from, Unset):
            returned_from = UNSET
        else:
            returned_from: None | str
            returned_from = self.returned_from

        if isinstance(self.returned_to, Unset):
            returned_to = UNSET
        else:
            returned_to: None | str
            returned_to = self.returned_to

        if isinstance(self.retained_from, Unset):
            retained_from = UNSET
        else:
            retained_from: None | str
            retained_from = self.retained_from

        if isinstance(self.retained_to, Unset):
            retained_to = UNSET
        else:
            retained_to: None | str
            retained_to = self.retained_to

        if isinstance(self.retention_limit, Unset):
            retention_limit = UNSET
        else:
            retention_limit = self.retention_limit

        if isinstance(self.semantics, Unset):
            semantics = UNSET
        else:
            semantics = self.semantics

        if isinstance(self.complete, Unset):
            complete = UNSET
        else:
            complete = self.complete

        if isinstance(self.truncated, Unset):
            truncated = UNSET
        else:
            truncated = self.truncated

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["items"] = items
        field_dict["next_cursor"] = next_cursor
        if not isinstance(returned_from, Unset):
            field_dict["returned_from"] = returned_from
        if not isinstance(returned_to, Unset):
            field_dict["returned_to"] = returned_to
        if not isinstance(retained_from, Unset):
            field_dict["retained_from"] = retained_from
        if not isinstance(retained_to, Unset):
            field_dict["retained_to"] = retained_to
        if not isinstance(retention_limit, Unset):
            field_dict["retention_limit"] = retention_limit
        if not isinstance(semantics, Unset):
            field_dict["semantics"] = semantics
        if not isinstance(complete, Unset):
            field_dict["complete"] = complete
        if not isinstance(truncated, Unset):
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditPageView.from_dict requires a mapping")
        d = dict(src_dict)
        items = [AuditEntry.from_dict(items_item_data) for items_item_data in d.pop("items")]

        if "returned_from" not in d:
            returned_from = UNSET
        else:
            returned_from = cast("None | str", d.pop("returned_from"))

        if "returned_to" not in d:
            returned_to = UNSET
        else:
            returned_to = cast("None | str", d.pop("returned_to"))

        if "retained_from" not in d:
            retained_from = UNSET
        else:
            retained_from = cast("None | str", d.pop("retained_from"))

        if "retained_to" not in d:
            retained_to = UNSET
        else:
            retained_to = cast("None | str", d.pop("retained_to"))

        if "retention_limit" not in d:
            retention_limit = UNSET
        else:
            retention_limit = d.pop("retention_limit")

        if "semantics" not in d:
            semantics = UNSET
        else:
            semantics = d.pop("semantics")

        if "complete" not in d:
            complete = UNSET
        else:
            complete = d.pop("complete")

        if "truncated" not in d:
            truncated = UNSET
        else:
            truncated = d.pop("truncated")

        next_cursor = cast("None | str", d.pop("next_cursor"))

        if cls is AuditPageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_page_view = cls(
                items,
                returned_from,
                returned_to,
                retained_from,
                retained_to,
                retention_limit,
                semantics,
                complete,
                truncated,
                next_cursor,
            )
        else:
            audit_page_view = cls(
                items=items,
                returned_from=returned_from,
                returned_to=returned_to,
                retained_from=retained_from,
                retained_to=retained_to,
                retention_limit=retention_limit,
                semantics=semantics,
                complete=complete,
                truncated=truncated,
                next_cursor=next_cursor,
            )

        if d or cls is not AuditPageView:
            audit_page_view.additional_properties = d
        return audit_page_view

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
from ..models.audit_entry import AuditEntry
