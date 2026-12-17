from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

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

    def __attrs_post_init__(self) -> None:
        if isinstance(self.detected_ms, int) and not isinstance(self.detected_ms, bool):
            if self.detected_ms < 0:
                raise ValueError("detected_ms must be >= 0")
        if isinstance(self.journal_from, int) and not isinstance(self.journal_from, bool):
            if self.journal_from < 0:
                raise ValueError("journal_from must be >= 0")
        if isinstance(self.journal_to, int) and not isinstance(self.journal_to, bool):
            if self.journal_to < 0:
                raise ValueError("journal_to must be >= 0")
        if isinstance(self.last_good, int) and not isinstance(self.last_good, bool):
            if self.last_good < 0:
                raise ValueError("last_good must be >= 0")
        if isinstance(self.node, int) and not isinstance(self.node, bool):
            if self.node < 0:
                raise ValueError("node must be >= 0")
        if isinstance(self.sealer, int) and not isinstance(self.sealer, bool):
            if self.sealer < 0:
                raise ValueError("sealer must be >= 0")
        if isinstance(self.unsealed_from, int) and not isinstance(self.unsealed_from, bool):
            if self.unsealed_from < 0:
                raise ValueError("unsealed_from must be >= 0")
        if isinstance(self.unsealed_to, int) and not isinstance(self.unsealed_to, bool):
            if self.unsealed_to < 0:
                raise ValueError("unsealed_to must be >= 0")
        if isinstance(self.node_seq, int) and not isinstance(self.node_seq, bool):
            if self.node_seq < 0:
                raise ValueError("node_seq must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        crypto = self.crypto

        if isinstance(self.detected_ms, int) and not isinstance(self.detected_ms, bool):
            if self.detected_ms < 0:
                raise ValueError("detected_ms must be >= 0")
        detected_ms = self.detected_ms

        host = self.host

        if isinstance(self.journal_from, int) and not isinstance(self.journal_from, bool):
            if self.journal_from < 0:
                raise ValueError("journal_from must be >= 0")
        journal_from = self.journal_from

        if isinstance(self.journal_to, int) and not isinstance(self.journal_to, bool):
            if self.journal_to < 0:
                raise ValueError("journal_to must be >= 0")
        journal_to = self.journal_to

        key_id = self.key_id

        kind = self.kind

        if isinstance(self.last_good, int) and not isinstance(self.last_good, bool):
            if self.last_good < 0:
                raise ValueError("last_good must be >= 0")
        last_good = self.last_good

        if isinstance(self.node, int) and not isinstance(self.node, bool):
            if self.node < 0:
                raise ValueError("node must be >= 0")
        node = self.node

        reason = self.reason

        if isinstance(self.sealer, int) and not isinstance(self.sealer, bool):
            if self.sealer < 0:
                raise ValueError("sealer must be >= 0")
        sealer = self.sealer

        sig_alg = self.sig_alg

        signature = self.signature

        if isinstance(self.unsealed_from, int) and not isinstance(self.unsealed_from, bool):
            if self.unsealed_from < 0:
                raise ValueError("unsealed_from must be >= 0")
        unsealed_from = self.unsealed_from

        if isinstance(self.unsealed_to, int) and not isinstance(self.unsealed_to, bool):
            if self.unsealed_to < 0:
                raise ValueError("unsealed_to must be >= 0")
        unsealed_to = self.unsealed_to

        if isinstance(self.node_seq, int) and not isinstance(self.node_seq, bool):
            if self.node_seq < 0:
                raise ValueError("node_seq must be >= 0")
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

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditBreakView.from_dict requires a mapping")
        d = dict(src_dict)
        crypto = d.pop("crypto")
        if not isinstance(crypto, str):
            raise TypeError("Expected a string for crypto")

        detected_ms = d.pop("detected_ms")
        if not isinstance(detected_ms, int) or isinstance(detected_ms, bool):
            raise TypeError("Expected an integer for detected_ms")
        if isinstance(detected_ms, int) and not isinstance(detected_ms, bool):
            if detected_ms < 0:
                raise ValueError("detected_ms must be >= 0")

        host = d.pop("host")
        if not isinstance(host, str):
            raise TypeError("Expected a string for host")

        journal_from = d.pop("journal_from")
        if not isinstance(journal_from, int) or isinstance(journal_from, bool):
            raise TypeError("Expected an integer for journal_from")
        if isinstance(journal_from, int) and not isinstance(journal_from, bool):
            if journal_from < 0:
                raise ValueError("journal_from must be >= 0")

        journal_to = d.pop("journal_to")
        if not isinstance(journal_to, int) or isinstance(journal_to, bool):
            raise TypeError("Expected an integer for journal_to")
        if isinstance(journal_to, int) and not isinstance(journal_to, bool):
            if journal_to < 0:
                raise ValueError("journal_to must be >= 0")

        key_id = d.pop("key_id")
        if not isinstance(key_id, str):
            raise TypeError("Expected a string for key_id")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        last_good = d.pop("last_good")
        if not isinstance(last_good, int) or isinstance(last_good, bool):
            raise TypeError("Expected an integer for last_good")
        if isinstance(last_good, int) and not isinstance(last_good, bool):
            if last_good < 0:
                raise ValueError("last_good must be >= 0")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if isinstance(node, int) and not isinstance(node, bool):
            if node < 0:
                raise ValueError("node must be >= 0")

        reason = d.pop("reason")
        if not isinstance(reason, str):
            raise TypeError("Expected a string for reason")

        sealer = d.pop("sealer")
        if not isinstance(sealer, int) or isinstance(sealer, bool):
            raise TypeError("Expected an integer for sealer")
        if isinstance(sealer, int) and not isinstance(sealer, bool):
            if sealer < 0:
                raise ValueError("sealer must be >= 0")

        sig_alg = d.pop("sig_alg")
        if not isinstance(sig_alg, str):
            raise TypeError("Expected a string for sig_alg")

        signature = d.pop("signature")
        if not isinstance(signature, str):
            raise TypeError("Expected a string for signature")

        unsealed_from = d.pop("unsealed_from")
        if not isinstance(unsealed_from, int) or isinstance(unsealed_from, bool):
            raise TypeError("Expected an integer for unsealed_from")
        if isinstance(unsealed_from, int) and not isinstance(unsealed_from, bool):
            if unsealed_from < 0:
                raise ValueError("unsealed_from must be >= 0")

        unsealed_to = d.pop("unsealed_to")
        if not isinstance(unsealed_to, int) or isinstance(unsealed_to, bool):
            raise TypeError("Expected an integer for unsealed_to")
        if isinstance(unsealed_to, int) and not isinstance(unsealed_to, bool):
            if unsealed_to < 0:
                raise ValueError("unsealed_to must be >= 0")

        node_seq = _parse_node_seq(d.pop("node_seq", UNSET))

        if isinstance(node_seq, int) and not isinstance(node_seq, bool):
            if node_seq < 0:
                raise ValueError("node_seq must be >= 0")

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
