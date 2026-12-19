from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.rate_history_correction import RateHistoryCorrection
    from ..models.rate_history_migration import RateHistoryMigration
    from ..models.rate_history_rate_card import RateHistoryRateCard
    from ..models.rate_history_span import RateHistorySpan


T = TypeVar("T", bound="RateHistoryEntry")


def _parse_base_key(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for base_key")
    return cast("None | str | Unset", data)


def _parse_correction(data: object) -> None | RateHistoryCorrection | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "from_ms" in data and "reason_sha256" in data:
            correction_type_0 = RateHistoryCorrection.from_dict(data)

            return correction_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for correction") from _last_err
    raise ValueError("Invalid value for correction")


def _parse_effective_until_ms(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for effective_until_ms")
    return cast("int | None | Unset", data)


def _parse_envelope(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for envelope")
    return cast("None | str | Unset", data)


def _parse_migrated_from(data: object) -> None | RateHistoryMigration | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "node" in data and "node_seq" in data and "opening" in data:
            migrated_from_type_0 = RateHistoryMigration.from_dict(data)

            return migrated_from_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for migrated_from") from _last_err
    raise ValueError("Invalid value for migrated_from")


@_attrs_define(repr=False)
class RateHistoryEntry:
    """One entry of the history: a whole rate card, and the instants it prices. A rate card prices
    an instant from its start, inclusive, to its end, exclusive.

        Attributes:
            actor (str): Who or what wrote the entry, exactly as stored. A correction stores the authenticated
                admin principal that submitted it; a configuration entry stores where it came from (`boot
                of node <id>`, or the text the configuration path supplied).
            appended_at_ms (int): When the entry was written, in milliseconds since the epoch.
            author (str): The stored author: `opening` (the first entry, from instant zero), `change` (a change of
                the configured rate card), `amend` (a correction) or `migrated` (copied from a node's
                journal).
            authored_from_ms (int): The start the writer stored with the entry, in milliseconds since the epoch, before any
                activation moved it. Equal to `effective_from_ms` unless an activation moved it.
            effective_from_ms (int): The first instant the entry's window covers, inclusive, in milliseconds since the
                epoch. A
                configuration entry's start is the instant its activation was authorized.
            entry_id (str): The id the ledger files counts priced by this entry under: the first 12 bytes of the
                SHA-256 of the key, 24 lowercase hexadecimal digits.
            in_force (list[RateHistorySpan]): The instants at which this entry IS the rate card in force, under the
                history's rule (of the
                live entries whose window covers an instant, the one with the highest key). Each span is
                start inclusive, end exclusive; the spans of all entries never overlap. Empty: the entry
                is voided or out-ranked wherever its window lies.
            key (str): The entry's identity: its key in the fleet-shared history, 40 lowercase hexadecimal digits.
                The same entry has the same key on every node and after every restart.
            rate_card (RateHistoryRateCard): A whole rate card, as the entry stores it. Every money figure is an exact
                decimal string.
            set_fields (list[str]): The rate card fields that changed from the entry it extended, as stored.
            voided (bool): The entry is VOID: it prices no instant. A voided entry's id stays known.
            writer_node (str): The durable id of the node that wrote the entry, 16 lowercase hexadecimal digits.
            written_as (str): How the entry was written: `configuration` (a configuration resolved a rate card) or
                `correction` (the amend verb, `POST /ledger/amend-rate-history`).
            base_key (None | str | Unset): The key of the entry this one extended, when it extended one.
            correction (None | RateHistoryCorrection | Unset): A correction's window and reason. Present exactly when
                `written_as` is `correction`.
            effective_until_ms (int | None | Unset): The first instant its window does not cover, exclusive, in milliseconds
                since the epoch.
                Absent: the window is open-ended. A configuration entry is stored open-ended; the entry
                written after it ends it, and `in_force` says where.
            envelope (None | str | Unset): The entry's stored correction envelope, as lowercase hexadecimal, when it has
                one.
            migrated_from (None | RateHistoryMigration | Unset): Where a migrated entry was copied from. Present exactly
                when `author` is `migrated`.
    """

    actor: str

    appended_at_ms: int

    author: str

    authored_from_ms: int

    effective_from_ms: int

    entry_id: str

    in_force: list[RateHistorySpan]

    key: str

    rate_card: RateHistoryRateCard

    set_fields: list[str]

    voided: bool

    writer_node: str

    written_as: str

    base_key: None | str | Unset = UNSET

    correction: None | RateHistoryCorrection | Unset = UNSET

    effective_until_ms: int | None | Unset = UNSET

    envelope: None | str | Unset = UNSET

    migrated_from: None | RateHistoryMigration | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.appended_at_ms, int) or isinstance(self.appended_at_ms, bool):
            raise TypeError("Expected an integer for appended_at_ms")
        if self.appended_at_ms < 0:
            raise ValueError("appended_at_ms must be >= 0")
        if self.appended_at_ms > 18446744073709551615:
            raise ValueError("appended_at_ms must be <= 18446744073709551615")
        if not isinstance(self.authored_from_ms, int) or isinstance(self.authored_from_ms, bool):
            raise TypeError("Expected an integer for authored_from_ms")
        if self.authored_from_ms < 0:
            raise ValueError("authored_from_ms must be >= 0")
        if self.authored_from_ms > 18446744073709551615:
            raise ValueError("authored_from_ms must be <= 18446744073709551615")
        if not isinstance(self.effective_from_ms, int) or isinstance(self.effective_from_ms, bool):
            raise TypeError("Expected an integer for effective_from_ms")
        if self.effective_from_ms < 0:
            raise ValueError("effective_from_ms must be >= 0")
        if self.effective_from_ms > 18446744073709551615:
            raise ValueError("effective_from_ms must be <= 18446744073709551615")
        if not isinstance(self.effective_until_ms, Unset) and self.effective_until_ms is not None:
            if not isinstance(self.effective_until_ms, int) or isinstance(self.effective_until_ms, bool):
                raise TypeError("Expected an integer for effective_until_ms")
            if self.effective_until_ms < 0:
                raise ValueError("effective_until_ms must be >= 0")
            if self.effective_until_ms > 18446744073709551615:
                raise ValueError("effective_until_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        actor = self.actor

        if not isinstance(self.appended_at_ms, int) or isinstance(self.appended_at_ms, bool):
            raise TypeError("Expected an integer for appended_at_ms")
        if self.appended_at_ms < 0:
            raise ValueError("appended_at_ms must be >= 0")
        if self.appended_at_ms > 18446744073709551615:
            raise ValueError("appended_at_ms must be <= 18446744073709551615")
        appended_at_ms = self.appended_at_ms

        author = self.author

        if not isinstance(self.authored_from_ms, int) or isinstance(self.authored_from_ms, bool):
            raise TypeError("Expected an integer for authored_from_ms")
        if self.authored_from_ms < 0:
            raise ValueError("authored_from_ms must be >= 0")
        if self.authored_from_ms > 18446744073709551615:
            raise ValueError("authored_from_ms must be <= 18446744073709551615")
        authored_from_ms = self.authored_from_ms

        if not isinstance(self.effective_from_ms, int) or isinstance(self.effective_from_ms, bool):
            raise TypeError("Expected an integer for effective_from_ms")
        if self.effective_from_ms < 0:
            raise ValueError("effective_from_ms must be >= 0")
        if self.effective_from_ms > 18446744073709551615:
            raise ValueError("effective_from_ms must be <= 18446744073709551615")
        effective_from_ms = self.effective_from_ms

        entry_id = self.entry_id

        in_force = [in_force_item_data.to_dict() for in_force_item_data in self.in_force]

        key = self.key

        rate_card = self.rate_card.to_dict()

        set_fields = self.set_fields

        voided = self.voided

        writer_node = self.writer_node

        written_as = self.written_as

        base_key: None | str | Unset
        if isinstance(self.base_key, Unset):
            base_key = UNSET
        else:
            base_key = self.base_key

        correction: dict[str, Any] | None | Unset
        if isinstance(self.correction, Unset):
            correction = UNSET
        elif isinstance(self.correction, RateHistoryCorrection):
            correction = self.correction.to_dict()
        else:
            correction = self.correction

        if not isinstance(self.effective_until_ms, Unset) and self.effective_until_ms is not None:
            if not isinstance(self.effective_until_ms, int) or isinstance(self.effective_until_ms, bool):
                raise TypeError("Expected an integer for effective_until_ms")
            if self.effective_until_ms < 0:
                raise ValueError("effective_until_ms must be >= 0")
            if self.effective_until_ms > 18446744073709551615:
                raise ValueError("effective_until_ms must be <= 18446744073709551615")
        effective_until_ms: int | None | Unset
        if isinstance(self.effective_until_ms, Unset):
            effective_until_ms = UNSET
        else:
            effective_until_ms = self.effective_until_ms

        envelope: None | str | Unset
        if isinstance(self.envelope, Unset):
            envelope = UNSET
        else:
            envelope = self.envelope

        migrated_from: dict[str, Any] | None | Unset
        if isinstance(self.migrated_from, Unset):
            migrated_from = UNSET
        elif isinstance(self.migrated_from, RateHistoryMigration):
            migrated_from = self.migrated_from.to_dict()
        else:
            migrated_from = self.migrated_from

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["actor"] = actor
        field_dict["appended_at_ms"] = appended_at_ms
        field_dict["author"] = author
        field_dict["authored_from_ms"] = authored_from_ms
        field_dict["effective_from_ms"] = effective_from_ms
        field_dict["entry_id"] = entry_id
        field_dict["in_force"] = in_force
        field_dict["key"] = key
        field_dict["rate_card"] = rate_card
        field_dict["set_fields"] = set_fields
        field_dict["voided"] = voided
        field_dict["writer_node"] = writer_node
        field_dict["written_as"] = written_as
        if not isinstance(base_key, Unset):
            field_dict["base_key"] = base_key
        if not isinstance(correction, Unset):
            field_dict["correction"] = correction
        if not isinstance(effective_until_ms, Unset):
            field_dict["effective_until_ms"] = effective_until_ms
        if not isinstance(envelope, Unset):
            field_dict["envelope"] = envelope
        if not isinstance(migrated_from, Unset):
            field_dict["migrated_from"] = migrated_from

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryEntry.from_dict requires a mapping")
        d = dict(src_dict)
        actor = d.pop("actor")
        if not isinstance(actor, str):
            raise TypeError("Expected a string for actor")

        appended_at_ms = d.pop("appended_at_ms")
        if not isinstance(appended_at_ms, int) or isinstance(appended_at_ms, bool):
            raise TypeError("Expected an integer for appended_at_ms")
        if appended_at_ms < 0:
            raise ValueError("appended_at_ms must be >= 0")
        if appended_at_ms > 18446744073709551615:
            raise ValueError("appended_at_ms must be <= 18446744073709551615")

        author = d.pop("author")
        if not isinstance(author, str):
            raise TypeError("Expected a string for author")

        authored_from_ms = d.pop("authored_from_ms")
        if not isinstance(authored_from_ms, int) or isinstance(authored_from_ms, bool):
            raise TypeError("Expected an integer for authored_from_ms")
        if authored_from_ms < 0:
            raise ValueError("authored_from_ms must be >= 0")
        if authored_from_ms > 18446744073709551615:
            raise ValueError("authored_from_ms must be <= 18446744073709551615")

        effective_from_ms = d.pop("effective_from_ms")
        if not isinstance(effective_from_ms, int) or isinstance(effective_from_ms, bool):
            raise TypeError("Expected an integer for effective_from_ms")
        if effective_from_ms < 0:
            raise ValueError("effective_from_ms must be >= 0")
        if effective_from_ms > 18446744073709551615:
            raise ValueError("effective_from_ms must be <= 18446744073709551615")

        entry_id = d.pop("entry_id")
        if not isinstance(entry_id, str):
            raise TypeError("Expected a string for entry_id")
        if re.fullmatch("^[0-9a-f]{24}$", entry_id) is None:
            raise ValueError("Invalid value for entry_id")

        _in_force = d.pop("in_force")
        if not isinstance(_in_force, list):
            raise TypeError("Expected a list for in_force")
        in_force = [RateHistorySpan.from_dict(in_force_item_data) for in_force_item_data in _in_force]

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")
        if re.fullmatch("^[0-9a-f]{40}$", key) is None:
            raise ValueError("Invalid value for key")

        rate_card = RateHistoryRateCard.from_dict(d.pop("rate_card"))

        _set_fields = d.pop("set_fields")
        if not isinstance(_set_fields, list):
            raise TypeError("Expected a list for set_fields")
        if not all(isinstance(item, str) for item in _set_fields):
            raise TypeError("Invalid list element for set_fields")
        set_fields = cast("list[str]", _set_fields)

        voided = d.pop("voided")
        if not isinstance(voided, bool):
            raise TypeError("Expected a boolean for voided")

        writer_node = d.pop("writer_node")
        if not isinstance(writer_node, str):
            raise TypeError("Expected a string for writer_node")
        if re.fullmatch("^[0-9a-f]{16}$", writer_node) is None:
            raise ValueError("Invalid value for writer_node")

        written_as = d.pop("written_as")
        if not isinstance(written_as, str):
            raise TypeError("Expected a string for written_as")

        base_key = _parse_base_key(d.pop("base_key", UNSET))

        correction = _parse_correction(d.pop("correction", UNSET))

        effective_until_ms = _parse_effective_until_ms(d.pop("effective_until_ms", UNSET))

        if not isinstance(effective_until_ms, Unset) and effective_until_ms is not None:
            if not isinstance(effective_until_ms, int) or isinstance(effective_until_ms, bool):
                raise TypeError("Expected an integer for effective_until_ms")
            if effective_until_ms < 0:
                raise ValueError("effective_until_ms must be >= 0")
            if effective_until_ms > 18446744073709551615:
                raise ValueError("effective_until_ms must be <= 18446744073709551615")

        envelope = _parse_envelope(d.pop("envelope", UNSET))

        migrated_from = _parse_migrated_from(d.pop("migrated_from", UNSET))

        if cls is RateHistoryEntry:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_entry = cls(
                actor,
                appended_at_ms,
                author,
                authored_from_ms,
                effective_from_ms,
                entry_id,
                in_force,
                key,
                rate_card,
                set_fields,
                voided,
                writer_node,
                written_as,
                base_key,
                correction,
                effective_until_ms,
                envelope,
                migrated_from,
            )
        else:
            rate_history_entry = cls(
                actor=actor,
                appended_at_ms=appended_at_ms,
                author=author,
                authored_from_ms=authored_from_ms,
                effective_from_ms=effective_from_ms,
                entry_id=entry_id,
                in_force=in_force,
                key=key,
                rate_card=rate_card,
                set_fields=set_fields,
                voided=voided,
                writer_node=writer_node,
                written_as=written_as,
                base_key=base_key,
                correction=correction,
                effective_until_ms=effective_until_ms,
                envelope=envelope,
                migrated_from=migrated_from,
            )

        if d or cls is not RateHistoryEntry:
            rate_history_entry.additional_properties = d
        return rate_history_entry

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
from ..models.rate_history_correction import RateHistoryCorrection
from ..models.rate_history_migration import RateHistoryMigration
from ..models.rate_history_rate_card import RateHistoryRateCard
from ..models.rate_history_span import RateHistorySpan
