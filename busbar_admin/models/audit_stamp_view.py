from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="AuditStampView")


def _parse_node_seq(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for node_seq")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class AuditStampView:
    """One page stamp (`audit.stamp.v1`): every signed field, and the WAL position it was read at.

    Attributes:
        crypto (str):
        down_from_ms (int):
        down_to_ms (int):
        every (int):
        fingerprint (str): Line `to`'s fingerprint, 64 lowercase hex digits.
        from_ (int):
        host (str):
        key_cert (int): The WAL `node_seq` of the certifying `notary_key` line; 0 for the Bootstrap key.
        key_id (str):
        kind (str): `live`, `final` or `after_restart`.
        node (int):
        sealer (int):
        sig_alg (str):
        signature (str): 128 lowercase hex digits.
        stamped_ms (int):
        to (int):
        node_seq (int | None | Unset): The WAL `node_seq` the stamp was read at; absent for a stamp read from a seal
            row.
    """

    crypto: str

    down_from_ms: int

    down_to_ms: int

    every: int

    fingerprint: str

    from_: int

    host: str

    key_cert: int

    key_id: str

    kind: str

    node: int

    sealer: int

    sig_alg: str

    signature: str

    stamped_ms: int

    to: int

    node_seq: int | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.down_from_ms, int) or isinstance(self.down_from_ms, bool):
            raise TypeError("Expected an integer for down_from_ms")
        if self.down_from_ms < 0:
            raise ValueError("down_from_ms must be >= 0")
        if self.down_from_ms > 18446744073709551615:
            raise ValueError("down_from_ms must be <= 18446744073709551615")
        if not isinstance(self.down_to_ms, int) or isinstance(self.down_to_ms, bool):
            raise TypeError("Expected an integer for down_to_ms")
        if self.down_to_ms < 0:
            raise ValueError("down_to_ms must be >= 0")
        if self.down_to_ms > 18446744073709551615:
            raise ValueError("down_to_ms must be <= 18446744073709551615")
        if not isinstance(self.every, int) or isinstance(self.every, bool):
            raise TypeError("Expected an integer for every")
        if self.every < 0:
            raise ValueError("every must be >= 0")
        if self.every > 18446744073709551615:
            raise ValueError("every must be <= 18446744073709551615")
        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        if not isinstance(self.key_cert, int) or isinstance(self.key_cert, bool):
            raise TypeError("Expected an integer for key_cert")
        if self.key_cert < 0:
            raise ValueError("key_cert must be >= 0")
        if self.key_cert > 18446744073709551615:
            raise ValueError("key_cert must be <= 18446744073709551615")
        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        if not isinstance(self.sealer, int) or isinstance(self.sealer, bool):
            raise TypeError("Expected an integer for sealer")
        if self.sealer < 0:
            raise ValueError("sealer must be >= 0")
        if self.sealer > 18446744073709551615:
            raise ValueError("sealer must be <= 18446744073709551615")
        if not isinstance(self.stamped_ms, int) or isinstance(self.stamped_ms, bool):
            raise TypeError("Expected an integer for stamped_ms")
        if self.stamped_ms < 0:
            raise ValueError("stamped_ms must be >= 0")
        if self.stamped_ms > 18446744073709551615:
            raise ValueError("stamped_ms must be <= 18446744073709551615")
        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")
        if not isinstance(self.node_seq, Unset) and self.node_seq is not None:
            if not isinstance(self.node_seq, int) or isinstance(self.node_seq, bool):
                raise TypeError("Expected an integer for node_seq")
            if self.node_seq < 0:
                raise ValueError("node_seq must be >= 0")
            if self.node_seq > 18446744073709551615:
                raise ValueError("node_seq must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        crypto = self.crypto

        if not isinstance(self.down_from_ms, int) or isinstance(self.down_from_ms, bool):
            raise TypeError("Expected an integer for down_from_ms")
        if self.down_from_ms < 0:
            raise ValueError("down_from_ms must be >= 0")
        if self.down_from_ms > 18446744073709551615:
            raise ValueError("down_from_ms must be <= 18446744073709551615")
        down_from_ms = self.down_from_ms

        if not isinstance(self.down_to_ms, int) or isinstance(self.down_to_ms, bool):
            raise TypeError("Expected an integer for down_to_ms")
        if self.down_to_ms < 0:
            raise ValueError("down_to_ms must be >= 0")
        if self.down_to_ms > 18446744073709551615:
            raise ValueError("down_to_ms must be <= 18446744073709551615")
        down_to_ms = self.down_to_ms

        if not isinstance(self.every, int) or isinstance(self.every, bool):
            raise TypeError("Expected an integer for every")
        if self.every < 0:
            raise ValueError("every must be >= 0")
        if self.every > 18446744073709551615:
            raise ValueError("every must be <= 18446744073709551615")
        every = self.every

        fingerprint = self.fingerprint

        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        from_ = self.from_

        host = self.host

        if not isinstance(self.key_cert, int) or isinstance(self.key_cert, bool):
            raise TypeError("Expected an integer for key_cert")
        if self.key_cert < 0:
            raise ValueError("key_cert must be >= 0")
        if self.key_cert > 18446744073709551615:
            raise ValueError("key_cert must be <= 18446744073709551615")
        key_cert = self.key_cert

        key_id = self.key_id

        kind = self.kind

        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        node = self.node

        if not isinstance(self.sealer, int) or isinstance(self.sealer, bool):
            raise TypeError("Expected an integer for sealer")
        if self.sealer < 0:
            raise ValueError("sealer must be >= 0")
        if self.sealer > 18446744073709551615:
            raise ValueError("sealer must be <= 18446744073709551615")
        sealer = self.sealer

        sig_alg = self.sig_alg

        signature = self.signature

        if not isinstance(self.stamped_ms, int) or isinstance(self.stamped_ms, bool):
            raise TypeError("Expected an integer for stamped_ms")
        if self.stamped_ms < 0:
            raise ValueError("stamped_ms must be >= 0")
        if self.stamped_ms > 18446744073709551615:
            raise ValueError("stamped_ms must be <= 18446744073709551615")
        stamped_ms = self.stamped_ms

        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")
        to = self.to

        if not isinstance(self.node_seq, Unset) and self.node_seq is not None:
            if not isinstance(self.node_seq, int) or isinstance(self.node_seq, bool):
                raise TypeError("Expected an integer for node_seq")
            if self.node_seq < 0:
                raise ValueError("node_seq must be >= 0")
            if self.node_seq > 18446744073709551615:
                raise ValueError("node_seq must be <= 18446744073709551615")
        node_seq: int | None | Unset
        if isinstance(self.node_seq, Unset):
            node_seq = UNSET
        else:
            node_seq = self.node_seq

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["crypto"] = crypto
        field_dict["down_from_ms"] = down_from_ms
        field_dict["down_to_ms"] = down_to_ms
        field_dict["every"] = every
        field_dict["fingerprint"] = fingerprint
        field_dict["from"] = from_
        field_dict["host"] = host
        field_dict["key_cert"] = key_cert
        field_dict["key_id"] = key_id
        field_dict["kind"] = kind
        field_dict["node"] = node
        field_dict["sealer"] = sealer
        field_dict["sig_alg"] = sig_alg
        field_dict["signature"] = signature
        field_dict["stamped_ms"] = stamped_ms
        field_dict["to"] = to
        if not isinstance(node_seq, Unset):
            field_dict["node_seq"] = node_seq

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditStampView.from_dict requires a mapping")
        d = dict(src_dict)
        crypto = d.pop("crypto")
        if not isinstance(crypto, str):
            raise TypeError("Expected a string for crypto")

        down_from_ms = d.pop("down_from_ms")
        if not isinstance(down_from_ms, int) or isinstance(down_from_ms, bool):
            raise TypeError("Expected an integer for down_from_ms")
        if down_from_ms < 0:
            raise ValueError("down_from_ms must be >= 0")
        if down_from_ms > 18446744073709551615:
            raise ValueError("down_from_ms must be <= 18446744073709551615")

        down_to_ms = d.pop("down_to_ms")
        if not isinstance(down_to_ms, int) or isinstance(down_to_ms, bool):
            raise TypeError("Expected an integer for down_to_ms")
        if down_to_ms < 0:
            raise ValueError("down_to_ms must be >= 0")
        if down_to_ms > 18446744073709551615:
            raise ValueError("down_to_ms must be <= 18446744073709551615")

        every = d.pop("every")
        if not isinstance(every, int) or isinstance(every, bool):
            raise TypeError("Expected an integer for every")
        if every < 0:
            raise ValueError("every must be >= 0")
        if every > 18446744073709551615:
            raise ValueError("every must be <= 18446744073709551615")

        fingerprint = d.pop("fingerprint")
        if not isinstance(fingerprint, str):
            raise TypeError("Expected a string for fingerprint")

        from_ = d.pop("from")
        if not isinstance(from_, int) or isinstance(from_, bool):
            raise TypeError("Expected an integer for from")
        if from_ < 0:
            raise ValueError("from must be >= 0")
        if from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")

        host = d.pop("host")
        if not isinstance(host, str):
            raise TypeError("Expected a string for host")

        key_cert = d.pop("key_cert")
        if not isinstance(key_cert, int) or isinstance(key_cert, bool):
            raise TypeError("Expected an integer for key_cert")
        if key_cert < 0:
            raise ValueError("key_cert must be >= 0")
        if key_cert > 18446744073709551615:
            raise ValueError("key_cert must be <= 18446744073709551615")

        key_id = d.pop("key_id")
        if not isinstance(key_id, str):
            raise TypeError("Expected a string for key_id")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if node < 0:
            raise ValueError("node must be >= 0")
        if node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")

        sealer = d.pop("sealer")
        if not isinstance(sealer, int) or isinstance(sealer, bool):
            raise TypeError("Expected an integer for sealer")
        if sealer < 0:
            raise ValueError("sealer must be >= 0")
        if sealer > 18446744073709551615:
            raise ValueError("sealer must be <= 18446744073709551615")

        sig_alg = d.pop("sig_alg")
        if not isinstance(sig_alg, str):
            raise TypeError("Expected a string for sig_alg")

        signature = d.pop("signature")
        if not isinstance(signature, str):
            raise TypeError("Expected a string for signature")

        stamped_ms = d.pop("stamped_ms")
        if not isinstance(stamped_ms, int) or isinstance(stamped_ms, bool):
            raise TypeError("Expected an integer for stamped_ms")
        if stamped_ms < 0:
            raise ValueError("stamped_ms must be >= 0")
        if stamped_ms > 18446744073709551615:
            raise ValueError("stamped_ms must be <= 18446744073709551615")

        to = d.pop("to")
        if not isinstance(to, int) or isinstance(to, bool):
            raise TypeError("Expected an integer for to")
        if to < 0:
            raise ValueError("to must be >= 0")
        if to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")

        node_seq = _parse_node_seq(d.pop("node_seq", UNSET))

        if not isinstance(node_seq, Unset) and node_seq is not None:
            if not isinstance(node_seq, int) or isinstance(node_seq, bool):
                raise TypeError("Expected an integer for node_seq")
            if node_seq < 0:
                raise ValueError("node_seq must be >= 0")
            if node_seq > 18446744073709551615:
                raise ValueError("node_seq must be <= 18446744073709551615")

        if cls is AuditStampView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_stamp_view = cls(
                crypto,
                down_from_ms,
                down_to_ms,
                every,
                fingerprint,
                from_,
                host,
                key_cert,
                key_id,
                kind,
                node,
                sealer,
                sig_alg,
                signature,
                stamped_ms,
                to,
                node_seq,
            )
        else:
            audit_stamp_view = cls(
                crypto=crypto,
                down_from_ms=down_from_ms,
                down_to_ms=down_to_ms,
                every=every,
                fingerprint=fingerprint,
                from_=from_,
                host=host,
                key_cert=key_cert,
                key_id=key_id,
                kind=kind,
                node=node,
                sealer=sealer,
                sig_alg=sig_alg,
                signature=signature,
                stamped_ms=stamped_ms,
                to=to,
                node_seq=node_seq,
            )

        if d or cls is not AuditStampView:
            audit_stamp_view.additional_properties = d
        return audit_stamp_view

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
