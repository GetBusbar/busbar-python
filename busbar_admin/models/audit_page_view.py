from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.audit_chain_span import AuditChainSpan
    from ..models.audit_entry import AuditEntry


T = TypeVar("T", bound="AuditPageView")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
    return cast("None | str", data)


def _parse_retained_from(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for retained_from")
    return cast("None | str", data)


def _parse_retained_to(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for retained_to")
    return cast("None | str", data)


def _parse_returned_from(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for returned_from")
    return cast("None | str", data)


def _parse_returned_to(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for returned_to")
    return cast("None | str", data)


@_attrs_define(repr=False)
class AuditPageView:
    """`GET /audit`: the cursor-paginated audit-log envelope (`{items, next_cursor}`, hand-rolled in the
    audit handler).

        Attributes:
            chains (list[AuditChainSpan]): Every chain the unfiltered view holds (one per node that wrote, plus `admin` when
                the
                deployment's single pre-node chain is retained), by chain id.
            complete (bool): Always false: this live filtered inventory does not prove complete audit coverage.
            items (list[AuditEntry]):
            late (bool): The page serves rows that arrived behind the cursor after it was handed out (a fork of a
                `seq` already read, a node's row stamped below the cursor, a chain new to the reader): they
                are the first `late_rows` items, before any row past the cursor, in chain then `(seq, hash)`
                order, so out of time order. The chain they belong to is re-read: rows the reader already
                holds may repeat, byte-identical; none is skipped.
            late_rows (str): How many of `items`, from the first, are such late rows, as a decimal string.
            missing (bool): Rows of ended chains the reader was already handed are no longer held (removed by retention
                or deleted) since its last page. Nothing unread is skipped; the ended chains still held are
                re-read, flagged `late`.
            next_cursor (None | str):
            overflow (bool): A re-read chain holds more forks than a reader is re-read past one by one (32): it is
                served complete, its line too, in `(seq, hash)` order, so the reader can rebuild it whole.
            retained_from (None | str): The `seq` of the oldest/newest record of the unfiltered view (in its own chain),
                observed
                with the items. Per-chain bounds are in `chains`.
            retained_to (None | str):
            retention_limit (str):
            returned_from (None | str): The `seq` of the first/last returned record (in its own chain), null for an empty
                page.
            returned_to (None | str):
            semantics (str): `live_offset` (legacy): concurrent appends/evictions may duplicate or skip rows across pages.
                `keyset`: a page resumes strictly after the last row's position (its `seq` when one `chain`
                is read, its fleet position otherwise), so no retained row is duplicated.
            truncated (bool): More matching rows existed in this observation.
    """

    chains: list[AuditChainSpan]

    complete: bool | Unset

    items: list[AuditEntry]

    late: bool

    late_rows: str

    missing: bool

    next_cursor: None | str

    overflow: bool

    retained_from: None | str | Unset

    retained_to: None | str | Unset

    retention_limit: str | Unset

    returned_from: None | str | Unset

    returned_to: None | str | Unset

    semantics: str | Unset

    truncated: bool | Unset

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chains = [chains_item_data.to_dict() for chains_item_data in self.chains]

        if isinstance(self.complete, Unset):
            complete = UNSET
        else:
            complete = self.complete

        items = [items_item_data.to_dict() for items_item_data in self.items]

        late = self.late

        late_rows = self.late_rows

        missing = self.missing

        next_cursor: None | str
        next_cursor = self.next_cursor

        overflow = self.overflow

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

        if isinstance(self.semantics, Unset):
            semantics = UNSET
        else:
            semantics = self.semantics

        if isinstance(self.truncated, Unset):
            truncated = UNSET
        else:
            truncated = self.truncated

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["chains"] = chains
        field_dict["items"] = items
        field_dict["late"] = late
        field_dict["late_rows"] = late_rows
        field_dict["missing"] = missing
        field_dict["next_cursor"] = next_cursor
        field_dict["overflow"] = overflow
        if not isinstance(complete, Unset):
            field_dict["complete"] = complete
        if not isinstance(retained_from, Unset):
            field_dict["retained_from"] = retained_from
        if not isinstance(retained_to, Unset):
            field_dict["retained_to"] = retained_to
        if not isinstance(retention_limit, Unset):
            field_dict["retention_limit"] = retention_limit
        if not isinstance(returned_from, Unset):
            field_dict["returned_from"] = returned_from
        if not isinstance(returned_to, Unset):
            field_dict["returned_to"] = returned_to
        if not isinstance(semantics, Unset):
            field_dict["semantics"] = semantics
        if not isinstance(truncated, Unset):
            field_dict["truncated"] = truncated

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditPageView.from_dict requires a mapping")
        d = dict(src_dict)
        _chains = d.pop("chains")
        if not isinstance(_chains, list):
            raise TypeError("Expected a list for chains")
        chains = [AuditChainSpan.from_dict(chains_item_data) for chains_item_data in _chains]

        if "complete" not in d:
            complete = UNSET
        else:
            complete = d.pop("complete")
        if complete is not UNSET and (not isinstance(complete, bool)):
            raise TypeError("Expected a boolean for complete")

        _items = d.pop("items")
        if not isinstance(_items, list):
            raise TypeError("Expected a list for items")
        items = [AuditEntry.from_dict(items_item_data) for items_item_data in _items]

        late = d.pop("late")
        if not isinstance(late, bool):
            raise TypeError("Expected a boolean for late")

        late_rows = d.pop("late_rows")
        if not isinstance(late_rows, str):
            raise TypeError("Expected a string for late_rows")

        missing = d.pop("missing")
        if not isinstance(missing, bool):
            raise TypeError("Expected a boolean for missing")

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        overflow = d.pop("overflow")
        if not isinstance(overflow, bool):
            raise TypeError("Expected a boolean for overflow")

        if "retained_from" not in d:
            retained_from = UNSET
        else:
            retained_from = _parse_retained_from(d.pop("retained_from"))

        if "retained_to" not in d:
            retained_to = UNSET
        else:
            retained_to = _parse_retained_to(d.pop("retained_to"))

        if "retention_limit" not in d:
            retention_limit = UNSET
        else:
            retention_limit = d.pop("retention_limit")
        if retention_limit is not UNSET and (not isinstance(retention_limit, str)):
            raise TypeError("Expected a string for retention_limit")

        if "returned_from" not in d:
            returned_from = UNSET
        else:
            returned_from = _parse_returned_from(d.pop("returned_from"))

        if "returned_to" not in d:
            returned_to = UNSET
        else:
            returned_to = _parse_returned_to(d.pop("returned_to"))

        if "semantics" not in d:
            semantics = UNSET
        else:
            semantics = d.pop("semantics")
        if semantics is not UNSET and (not isinstance(semantics, str)):
            raise TypeError("Expected a string for semantics")

        if "truncated" not in d:
            truncated = UNSET
        else:
            truncated = d.pop("truncated")
        if truncated is not UNSET and (not isinstance(truncated, bool)):
            raise TypeError("Expected a boolean for truncated")

        if cls is AuditPageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_page_view = cls(
                chains,
                complete,
                items,
                late,
                late_rows,
                missing,
                next_cursor,
                overflow,
                retained_from,
                retained_to,
                retention_limit,
                returned_from,
                returned_to,
                semantics,
                truncated,
            )
        else:
            audit_page_view = cls(
                chains=chains,
                complete=complete,
                items=items,
                late=late,
                late_rows=late_rows,
                missing=missing,
                next_cursor=next_cursor,
                overflow=overflow,
                retained_from=retained_from,
                retained_to=retained_to,
                retention_limit=retention_limit,
                returned_from=returned_from,
                returned_to=returned_to,
                semantics=semantics,
                truncated=truncated,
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
from ..models.audit_chain_span import AuditChainSpan
from ..models.audit_entry import AuditEntry
