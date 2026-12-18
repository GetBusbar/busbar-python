from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.audit_break_view import AuditBreakView
    from ..models.audit_chain_record_view import AuditChainRecordView
    from ..models.audit_range_gap_view import AuditRangeGapView
    from ..models.audit_retention_view import AuditRetentionView
    from ..models.audit_seal_row_view import AuditSealRowView
    from ..models.audit_stamp_view import AuditStampView


T = TypeVar("T", bound="AuditChainRangeView")


def _parse_anchor(data: object) -> AuditStampView | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "node" in data
            and "from" in data
            and "to" in data
            and "fingerprint" in data
            and "kind" in data
            and "sealer" in data
            and "host" in data
            and "every" in data
            and "stamped_ms" in data
            and "down_from_ms" in data
            and "down_to_ms" in data
            and "crypto" in data
            and "sig_alg" in data
            and "key_id" in data
            and "key_cert" in data
            and "signature" in data
        ):
            anchor_type_0 = AuditStampView.from_dict(data)

            return anchor_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for anchor") from _last_err
    raise ValueError("Invalid value for anchor")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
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


def _parse_seal_row(data: object) -> AuditSealRowView | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "outcome" in data:
            seal_row_type_0 = AuditSealRowView.from_dict(data)

            return seal_row_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for seal_row") from _last_err
    raise ValueError("Invalid value for seal_row")


def _parse_stamps_item(data: object) -> AuditBreakView | AuditStampView:
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "node" in data
            and "from" in data
            and "to" in data
            and "fingerprint" in data
            and "kind" in data
            and "sealer" in data
            and "host" in data
            and "every" in data
            and "stamped_ms" in data
            and "down_from_ms" in data
            and "down_to_ms" in data
            and "crypto" in data
            and "sig_alg" in data
            and "key_id" in data
            and "key_cert" in data
            and "signature" in data
        ):
            componentsschemas_audit_evidence_view_type_0 = AuditStampView.from_dict(data)

            return componentsschemas_audit_evidence_view_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if (
            isinstance(data, dict)
            and "kind" in data
            and "node" in data
            and "sealer" in data
            and "last_good" in data
            and "unsealed_from" in data
            and "unsealed_to" in data
            and "journal_from" in data
            and "journal_to" in data
            and "reason" in data
            and "detected_ms" in data
            and "host" in data
            and "crypto" in data
            and "sig_alg" in data
            and "key_id" in data
            and "signature" in data
        ):
            componentsschemas_audit_evidence_view_type_1 = AuditBreakView.from_dict(data)

            return componentsschemas_audit_evidence_view_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for stamps_item") from _last_err
    raise ValueError("Invalid value for stamps_item")


@_attrs_define(repr=False)
class AuditChainRangeView:
    """`GET /audit/range`: records by position, `from` through `to` inclusive, each carrying every
    field its fingerprint was taken over, under the link recipe (`busbar.audit.link.v1`), with the
    evidence that authenticates them (SEALING-FIX r20 §3.5 "Reads").

        Attributes:
            algorithm (str):
            anchor (AuditStampView | None): The covering stamp of the page's last line (the first stamp whose `to` is at or
                after
                it), or null when none exists yet.
            certs (list[AuditChainRecordView]): The `notary_key` line each returned stamp's `key_cert` names.
            complete (bool): True only on the last page when this traversal found every requested position.
            cover (list[AuditChainRecordView]): The lines after the page's last line up to its covering stamp:
                authentication evidence,
                not part of the range.
            from_ (int):
            gaps (list[AuditRangeGapView]):
            incomplete (bool): A prior or current page had missing/oversized journal data or an audit gap.
            next_cursor (None | str): Round-trip with the original from/to. May be present even when records is empty.
            recipe (str):
            records (list[AuditChainRecordView]):
            retention (AuditRetentionView):
            returned_from (None | str):
            returned_to (None | str):
            scan_limit (str):
            scanned_positions (str):
            seal_row (AuditSealRowView | None): The node's `sealed:<node>` row, or null when there is none.
            semantics (str): `bounded_live_range`: upper bound is fixed, retention is live, no snapshot is retained.
            signature_domain (str):
            snapshot_to (str): Fixed upper audit position captured on the first page; exact decimal string.
            stamps (list[AuditBreakView | AuditStampView]): Every page stamp over the page's lines plus the covering stamp
                of its last line, and every
                break notice over the walked lines (`kind` `break`).
            to (int):
            truncated (bool): There is more bounded scanning to do.
    """

    algorithm: str

    anchor: AuditStampView | None

    certs: list[AuditChainRecordView]

    complete: bool

    cover: list[AuditChainRecordView]

    from_: int

    gaps: list[AuditRangeGapView]

    incomplete: bool

    next_cursor: None | str

    recipe: str

    records: list[AuditChainRecordView]

    retention: AuditRetentionView

    returned_from: None | str

    returned_to: None | str

    scan_limit: str

    scanned_positions: str

    seal_row: AuditSealRowView | None

    semantics: str

    signature_domain: str

    snapshot_to: str

    stamps: list[AuditBreakView | AuditStampView]

    to: int

    truncated: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        anchor: dict[str, Any] | None
        if isinstance(self.anchor, AuditStampView):
            anchor = self.anchor.to_dict()
        else:
            anchor = self.anchor

        certs = [certs_item_data.to_dict() for certs_item_data in self.certs]

        complete = self.complete

        cover = [cover_item_data.to_dict() for cover_item_data in self.cover]

        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        from_ = self.from_

        gaps = [gaps_item_data.to_dict() for gaps_item_data in self.gaps]

        incomplete = self.incomplete

        next_cursor: None | str
        next_cursor = self.next_cursor

        recipe = self.recipe

        records = [records_item_data.to_dict() for records_item_data in self.records]

        retention = self.retention.to_dict()

        returned_from: None | str
        returned_from = self.returned_from

        returned_to: None | str
        returned_to = self.returned_to

        scan_limit = self.scan_limit

        scanned_positions = self.scanned_positions

        seal_row: dict[str, Any] | None
        if isinstance(self.seal_row, AuditSealRowView):
            seal_row = self.seal_row.to_dict()
        else:
            seal_row = self.seal_row

        semantics = self.semantics

        signature_domain = self.signature_domain

        snapshot_to = self.snapshot_to

        stamps = []
        for stamps_item_data in self.stamps:
            stamps_item: dict[str, Any]
            stamps_item = stamps_item_data.to_dict()

            stamps.append(stamps_item)

        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")
        to = self.to

        truncated = self.truncated

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["algorithm"] = algorithm
        field_dict["anchor"] = anchor
        field_dict["certs"] = certs
        field_dict["complete"] = complete
        field_dict["cover"] = cover
        field_dict["from"] = from_
        field_dict["gaps"] = gaps
        field_dict["incomplete"] = incomplete
        field_dict["next_cursor"] = next_cursor
        field_dict["recipe"] = recipe
        field_dict["records"] = records
        field_dict["retention"] = retention
        field_dict["returned_from"] = returned_from
        field_dict["returned_to"] = returned_to
        field_dict["scan_limit"] = scan_limit
        field_dict["scanned_positions"] = scanned_positions
        field_dict["seal_row"] = seal_row
        field_dict["semantics"] = semantics
        field_dict["signature_domain"] = signature_domain
        field_dict["snapshot_to"] = snapshot_to
        field_dict["stamps"] = stamps
        field_dict["to"] = to
        field_dict["truncated"] = truncated

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainRangeView.from_dict requires a mapping")
        d = dict(src_dict)
        algorithm = d.pop("algorithm")
        if not isinstance(algorithm, str):
            raise TypeError("Expected a string for algorithm")

        anchor = _parse_anchor(d.pop("anchor"))

        _certs = d.pop("certs")
        if not isinstance(_certs, list):
            raise TypeError("Expected a list for certs")
        certs = [AuditChainRecordView.from_dict(certs_item_data) for certs_item_data in _certs]

        complete = d.pop("complete")
        if not isinstance(complete, bool):
            raise TypeError("Expected a boolean for complete")

        _cover = d.pop("cover")
        if not isinstance(_cover, list):
            raise TypeError("Expected a list for cover")
        cover = [AuditChainRecordView.from_dict(cover_item_data) for cover_item_data in _cover]

        from_ = d.pop("from")
        if not isinstance(from_, int) or isinstance(from_, bool):
            raise TypeError("Expected an integer for from")
        if from_ < 0:
            raise ValueError("from must be >= 0")
        if from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")

        _gaps = d.pop("gaps")
        if not isinstance(_gaps, list):
            raise TypeError("Expected a list for gaps")
        gaps = [AuditRangeGapView.from_dict(gaps_item_data) for gaps_item_data in _gaps]

        incomplete = d.pop("incomplete")
        if not isinstance(incomplete, bool):
            raise TypeError("Expected a boolean for incomplete")

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        recipe = d.pop("recipe")
        if not isinstance(recipe, str):
            raise TypeError("Expected a string for recipe")

        _records = d.pop("records")
        if not isinstance(_records, list):
            raise TypeError("Expected a list for records")
        records = [AuditChainRecordView.from_dict(records_item_data) for records_item_data in _records]

        retention = AuditRetentionView.from_dict(d.pop("retention"))

        returned_from = _parse_returned_from(d.pop("returned_from"))

        returned_to = _parse_returned_to(d.pop("returned_to"))

        scan_limit = d.pop("scan_limit")
        if not isinstance(scan_limit, str):
            raise TypeError("Expected a string for scan_limit")

        scanned_positions = d.pop("scanned_positions")
        if not isinstance(scanned_positions, str):
            raise TypeError("Expected a string for scanned_positions")

        seal_row = _parse_seal_row(d.pop("seal_row"))

        semantics = d.pop("semantics")
        if not isinstance(semantics, str):
            raise TypeError("Expected a string for semantics")

        signature_domain = d.pop("signature_domain")
        if not isinstance(signature_domain, str):
            raise TypeError("Expected a string for signature_domain")

        snapshot_to = d.pop("snapshot_to")
        if not isinstance(snapshot_to, str):
            raise TypeError("Expected a string for snapshot_to")

        _stamps = d.pop("stamps")
        if not isinstance(_stamps, list):
            raise TypeError("Expected a list for stamps")
        stamps = []
        for stamps_item_data in _stamps:
            stamps_item = _parse_stamps_item(stamps_item_data)

            stamps.append(stamps_item)

        to = d.pop("to")
        if not isinstance(to, int) or isinstance(to, bool):
            raise TypeError("Expected an integer for to")
        if to < 0:
            raise ValueError("to must be >= 0")
        if to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")

        truncated = d.pop("truncated")
        if not isinstance(truncated, bool):
            raise TypeError("Expected a boolean for truncated")

        if cls is AuditChainRangeView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_range_view = cls(
                algorithm,
                anchor,
                certs,
                complete,
                cover,
                from_,
                gaps,
                incomplete,
                next_cursor,
                recipe,
                records,
                retention,
                returned_from,
                returned_to,
                scan_limit,
                scanned_positions,
                seal_row,
                semantics,
                signature_domain,
                snapshot_to,
                stamps,
                to,
                truncated,
            )
        else:
            audit_chain_range_view = cls(
                algorithm=algorithm,
                anchor=anchor,
                certs=certs,
                complete=complete,
                cover=cover,
                from_=from_,
                gaps=gaps,
                incomplete=incomplete,
                next_cursor=next_cursor,
                recipe=recipe,
                records=records,
                retention=retention,
                returned_from=returned_from,
                returned_to=returned_to,
                scan_limit=scan_limit,
                scanned_positions=scanned_positions,
                seal_row=seal_row,
                semantics=semantics,
                signature_domain=signature_domain,
                snapshot_to=snapshot_to,
                stamps=stamps,
                to=to,
                truncated=truncated,
            )

        if d or cls is not AuditChainRangeView:
            audit_chain_range_view.additional_properties = d
        return audit_chain_range_view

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
from ..models.audit_break_view import AuditBreakView
from ..models.audit_chain_record_view import AuditChainRecordView
from ..models.audit_range_gap_view import AuditRangeGapView
from ..models.audit_retention_view import AuditRetentionView
from ..models.audit_seal_row_view import AuditSealRowView
from ..models.audit_stamp_view import AuditStampView
