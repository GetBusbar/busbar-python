from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.ledger_migration_marker import LedgerMigrationMarker


T = TypeVar("T", bound="LedgerMigration")


def _parse_marker(data: object) -> LedgerMigrationMarker | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "checkpoint_seq" in data
            and "node" in data
            and "sealed_at" in data
            and "body_hash" in data
            and "balances" in data
            and "cells_read" in data
            and "rate_card_version" in data
        ):
            marker_type_0 = LedgerMigrationMarker.from_dict(data)

            return marker_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for marker") from _last_err
    raise ValueError("Invalid value for marker")


@_attrs_define(repr=False)
class LedgerMigration:
    """`GET /ledger/migration`: always `migrated: false` and `marker: null`. The previous release's rows
    are the ledger's counts, read as they are, so no migration marker is sealed. `migrated` is a
    field of its own rather than inferred from a null marker.

        Attributes:
            marker (LedgerMigrationMarker | None):
            migrated (bool):
    """

    marker: LedgerMigrationMarker | None

    migrated: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        marker: dict[str, Any] | None
        if isinstance(self.marker, LedgerMigrationMarker):
            marker = self.marker.to_dict()
        else:
            marker = self.marker

        migrated = self.migrated

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["marker"] = marker
        field_dict["migrated"] = migrated

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LedgerMigration.from_dict requires a mapping")
        d = dict(src_dict)

        marker = _parse_marker(d.pop("marker"))

        migrated = d.pop("migrated")
        if not isinstance(migrated, bool):
            raise TypeError("Expected a boolean for migrated")

        if cls is LedgerMigration:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            ledger_migration = cls(
                marker,
                migrated,
            )
        else:
            ledger_migration = cls(
                marker=marker,
                migrated=migrated,
            )

        if d or cls is not LedgerMigration:
            ledger_migration.additional_properties = d
        return ledger_migration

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
from ..models.ledger_migration_marker import LedgerMigrationMarker
