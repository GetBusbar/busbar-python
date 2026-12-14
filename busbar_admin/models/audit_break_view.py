from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditBreakView")


def _parse_node_seq(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for node_seq")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class AuditBreakView:
    """One break notice (`audit.break.v1`, `kind` `break`): it vouches for no line.

    Attributes:
        crypto (str):
        detected_ms (int):
        host (str):
        journal_from (int):
        journal_to (int):
        key_id (str):
        kind (str): `break`.
        last_good (int):
        node (int):
        reason (str):
        sealer (int):
        sig_alg (str):
        signature (str): 128 lowercase hex digits.
        unsealed_from (int):
        unsealed_to (int):
        node_seq (int | None | Unset): The WAL `node_seq` the notice was read at; absent for a notice read from a seal
            row.
    """

    crypto: str

    detected_ms: int

    host: str

    journal_from: int

    journal_to: int

    key_id: str

    kind: str

    last_good: int

    node: int

    reason: str

    sealer: int

    sig_alg: str

    signature: str

    unsealed_from: int

    unsealed_to: int

    node_seq: int | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        crypto = self.crypto

        detected_ms = self.detected_ms

        host = self.host

        journal_from = self.journal_from

        journal_to = self.journal_to

        key_id = self.key_id

        kind = self.kind

        last_good = self.last_good

        node = self.node

        reason = self.reason

        sealer = self.sealer

        sig_alg = self.sig_alg

        signature = self.signature

        unsealed_from = self.unsealed_from

        unsealed_to = self.unsealed_to

        node_seq: int | None | Unset
        if isinstance(self.node_seq, Unset):
            node_seq = UNSET
        else:
            node_seq = self.node_seq

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["crypto"] = crypto
        field_dict["detected_ms"] = detected_ms
        field_dict["host"] = host
        field_dict["journal_from"] = journal_from
        field_dict["journal_to"] = journal_to
        field_dict["key_id"] = key_id
        field_dict["kind"] = kind
        field_dict["last_good"] = last_good
        field_dict["node"] = node
        field_dict["reason"] = reason
        field_dict["sealer"] = sealer
        field_dict["sig_alg"] = sig_alg
        field_dict["signature"] = signature
        field_dict["unsealed_from"] = unsealed_from
        field_dict["unsealed_to"] = unsealed_to
        if not isinstance(node_seq, Unset):
            field_dict["node_seq"] = node_seq

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditBreakView.from_dict requires a mapping")
        d = dict(src_dict)
        crypto = d.pop("crypto")

        detected_ms = d.pop("detected_ms")

        host = d.pop("host")

        journal_from = d.pop("journal_from")

        journal_to = d.pop("journal_to")

        key_id = d.pop("key_id")

        kind = d.pop("kind")

        last_good = d.pop("last_good")

        node = d.pop("node")

        reason = d.pop("reason")

        sealer = d.pop("sealer")

        sig_alg = d.pop("sig_alg")

        signature = d.pop("signature")

        unsealed_from = d.pop("unsealed_from")

        unsealed_to = d.pop("unsealed_to")

        node_seq = _parse_node_seq(d.pop("node_seq", UNSET))

        if cls is AuditBreakView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_break_view = cls(
                crypto,
                detected_ms,
                host,
                journal_from,
                journal_to,
                key_id,
                kind,
                last_good,
                node,
                reason,
                sealer,
                sig_alg,
                signature,
                unsealed_from,
                unsealed_to,
                node_seq,
            )
        else:
            audit_break_view = cls(
                crypto=crypto,
                detected_ms=detected_ms,
                host=host,
                journal_from=journal_from,
                journal_to=journal_to,
                key_id=key_id,
                kind=kind,
                last_good=last_good,
                node=node,
                reason=reason,
                sealer=sealer,
                sig_alg=sig_alg,
                signature=signature,
                unsealed_from=unsealed_from,
                unsealed_to=unsealed_to,
                node_seq=node_seq,
            )

        if d or cls is not AuditBreakView:
            audit_break_view.additional_properties = d
        return audit_break_view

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
