from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.audit_data import AuditData


T = TypeVar("T", bound="AuditEntry")


def _parse_config_generation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for config_generation")
    return cast("None | str", data)


def _parse_idempotency_key(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for idempotency_key")
    return cast("None | str", data)


def _parse_instance(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for instance")
    return cast("None | str", data)


def _parse_kind(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for kind")
    return cast("None | str", data)


def _parse_request_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for request_id")
    return cast("None | str", data)


def _parse_at_ms(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for at_ms")
    return cast("int | None | Unset", data)


def _parse_client_request_id(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for client_request_id")
    return cast("None | str | Unset", data)


def _parse_operation_id(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for operation_id")
    return cast("None | str | Unset", data)


def _parse_trace_id(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for trace_id")
    return cast("None | str | Unset", data)


def _parse_unconditional(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for unconditional")
    return cast("bool | None | Unset", data)


@_attrs_define(repr=False)
class AuditEntry:
    """One admin audit record. `outcome` is a stable token tooling can branch on. The record is
    HASH-CHAINED for tamper-EVIDENCE: `hash` is the SHA-256 of bytes fixed by this record's own
    `scheme` (the recipe is on `hash`), and `prev_hash` is the preceding entry's `hash`. Recomputing
    the chain detects any altered/reordered/deleted entry (detection, not prevention; a compromised
    host can still rewrite the whole chain; prevention is shipping the log off-box to a SIEM).

        Attributes:
            action (str): The action, `noun.verb` (e.g. `hook.register`, `hook.delete`).
            chain (str): The chain this record belongs to: the node id of the node that wrote it (`node_<16 hex>`), or
                `admin` for the deployment's single chain from before per-node chains (1.5.5 and earlier
                1.6 builds; closed, never appended to by a node). Every node writes its own chain; `seq` and
                `prev_hash` are positions within this chain only. Default: 'admin'.
            config_generation (None | str): The durable config generation after the change (the `config_generation` `GET
                /info` and
                the config ETag report, never the per-process `config_version`), as a decimal string: on
                every applied row of a config-changing request, null otherwise.
            data (AuditData): Members typed per action (the `x-busbar-audit-actions` catalogue); `{}` when the action has
                none.
            hash_ (str): The tamper-evidence digest: lowercase hex SHA-256 over the bytes this record's `scheme` names.
                Integers are written in decimal ASCII and strings as their UTF-8 bytes unless stated.

                Scheme 1: `prev_hash|seq|ts|action|resource|outcome|principal`, the fields joined by `|`
                (1.5.5's formula).

                Scheme 2: `prev_hash|seq` as in scheme 1, then one zero byte (0x00), then `ts`, `action`,
                `resource`, `outcome` and `principal`, each as its byte length (8 bytes, big-endian) followed
                by its bytes; `ts` is its 8-byte big-endian value, so its length is 8.

                Scheme 3 (ADMIN-API-1.6 section 7.2): `prev_hash|seq` as before, then the row suffix: one 0x03
                byte, `ts` as scheme 2 writes it, `action`, `resource`, `outcome` and `principal` each
                length-prefixed, then `config_generation`, `request_id`, `idempotency_key`, `kind` and
                `instance` (each length-prefixed: a single 0x00 byte when absent, 0x01 and the bytes when
                present), `sections_changed` (an 8-byte big-endian count, then each name length-prefixed),
                `severity` and `message` (length-prefixed) and `data` as one length-prefixed field holding its
                canonical JSON (members in ascending order of their names' UTF-8 bytes, no whitespace,
                minimal string escapes), so every member of `data` is inside the digest.

                Scheme 4 (the admin API 1.6 single-shape design, section 7.1): `prev_hash|seq` as before, then one 0x04 byte
                and scheme 3's row fields in scheme 3's order and framing (`ts` is `at_ms` divided by 1000),
                then `at_ms` as its 8-byte big-endian value, then `client_request_id`, `trace_id`,
                `operation_id` and `on_behalf_of` (each framed like `request_id`), then `unconditional` as one
                byte (0x01 when true, 0x00 when false), then `before_digest` and `after_digest` (framed like
                `request_id`). A member this record does not serve is absent (a single 0x00 field).
            idempotency_key (None | str): The request's `Idempotency-Key`, null when it carried none.
            instance (None | str): The instance an engine event is about.
            kind (None | str): The engine kind of the instance an engine event is about.
            message (str): Core-written text for the row; empty for rows from before scheme 3. Default: ''.
            outcome (str): Stable outcome token: `applied` (mutation committed) | `rejected` (validation/conflict, nothing
                changed) | `degraded` (the engine recorded a fault or reduced function; no write was refused).
            prev_hash (str): The preceding entry's `hash` (empty for the first entry of the process, or the oldest retained
                entry whose predecessor was pruned).
            principal (str): WHO: the authenticated principal id that attempted the mutation (`admin` for the operator
                token; a virtual-key id or an external module's principal id otherwise). Attribution, never a
                credential.
            request_id (None | str): The admin request's id (its `X-Request-Id`), null for a row no request caused.
            resource (str): The resource acted on (e.g. `hook:compress`). Never a secret.
            scheme (int): WHICH RECIPE `hash` was sealed under: 1 (the 1.5.5 pipe join), 2 (length-prefixed fields), 3 (the
                row fields)
                or 4 (the row fields and the request fields); all are stated on `hash`. A record is sealed under 4
                when it is written through the row path (`AUDIT.record_by` and `emit_row_now`: every admin
                request's rows; an earlier engine sealed those under 3), under 1 otherwise when its
                `action`, `resource` and `outcome` carry no `|`, and under 2 when they do, so its fields always
                read back exactly. A
                record without this field is scheme 1. A verifier checks each record under its own scheme. Default: 1.
            sections_changed (list[str]): The config sections the change touched (empty when it touched none, or none is
                known).
            seq (int): Monotonic sequence number within `chain` (1-based).
            severity (str): `info`, `warning` or `error`. Default: 'info'.
            ts (int): Unix seconds when the mutation was attempted.
            at_ms (int | None | Unset): Epoch milliseconds of the same instant as `ts`, sealed by scheme 4; absent on older
                schemes.
            client_request_id (None | str | Unset): Scheme 4: the caller's own `X-Request-Id`, kept beside the minted
                `request_id`; absent when
                the request sent none (or an invalid one), and on older schemes.
            operation_id (None | str | Unset): Scheme 4: the operation the request created (`GET /operations/{key}` serves
                the same id);
                absent when it created none, and on older schemes.
            trace_id (None | str | Unset): Scheme 4: the W3C trace id the request arrived in (32 lowercase hex digits);
                absent when it
                arrived in none, and on older schemes.
            unconditional (bool | None | Unset): Scheme 4: whether the request was admitted on `If-Match: *`, a deliberately
                unconditional
                mutation; absent on older schemes.
    """

    action: str

    config_generation: None | str

    data: AuditData

    hash_: str

    idempotency_key: None | str

    instance: None | str

    kind: None | str

    outcome: str

    prev_hash: str

    principal: str

    request_id: None | str

    resource: str

    sections_changed: list[str]

    seq: int

    ts: int

    chain: str = "admin"

    message: str = ""

    scheme: int | Unset = 1

    severity: str = "info"

    at_ms: int | None | Unset = UNSET

    client_request_id: None | str | Unset = UNSET

    operation_id: None | str | Unset = UNSET

    trace_id: None | str | Unset = UNSET

    unconditional: bool | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.scheme, Unset):
            if not isinstance(self.scheme, int) or isinstance(self.scheme, bool):
                raise TypeError("Expected an integer for scheme")
            if self.scheme < 0:
                raise ValueError("scheme must be >= 0")
            if self.scheme > 255:
                raise ValueError("scheme must be <= 255")
        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")
        if not isinstance(self.ts, int) or isinstance(self.ts, bool):
            raise TypeError("Expected an integer for ts")
        if self.ts < 0:
            raise ValueError("ts must be >= 0")
        if self.ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")
        if not isinstance(self.at_ms, Unset) and self.at_ms is not None:
            if not isinstance(self.at_ms, int) or isinstance(self.at_ms, bool):
                raise TypeError("Expected an integer for at_ms")
            if self.at_ms < 0:
                raise ValueError("at_ms must be >= 0")
            if self.at_ms > 18446744073709551615:
                raise ValueError("at_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        chain = self.chain

        config_generation: None | str
        config_generation = self.config_generation

        data = self.data.to_dict()

        hash_ = self.hash_

        idempotency_key: None | str
        idempotency_key = self.idempotency_key

        instance: None | str
        instance = self.instance

        kind: None | str
        kind = self.kind

        message = self.message

        outcome = self.outcome

        prev_hash = self.prev_hash

        principal = self.principal

        request_id: None | str
        request_id = self.request_id

        resource = self.resource

        if not isinstance(self.scheme, Unset):
            if not isinstance(self.scheme, int) or isinstance(self.scheme, bool):
                raise TypeError("Expected an integer for scheme")
            if self.scheme < 0:
                raise ValueError("scheme must be >= 0")
            if self.scheme > 255:
                raise ValueError("scheme must be <= 255")
        if isinstance(self.scheme, Unset):
            scheme = UNSET
        else:
            scheme = self.scheme

        sections_changed = self.sections_changed

        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")
        seq = self.seq

        severity = self.severity

        if not isinstance(self.ts, int) or isinstance(self.ts, bool):
            raise TypeError("Expected an integer for ts")
        if self.ts < 0:
            raise ValueError("ts must be >= 0")
        if self.ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")
        ts = self.ts

        if not isinstance(self.at_ms, Unset) and self.at_ms is not None:
            if not isinstance(self.at_ms, int) or isinstance(self.at_ms, bool):
                raise TypeError("Expected an integer for at_ms")
            if self.at_ms < 0:
                raise ValueError("at_ms must be >= 0")
            if self.at_ms > 18446744073709551615:
                raise ValueError("at_ms must be <= 18446744073709551615")
        at_ms: int | None | Unset
        if isinstance(self.at_ms, Unset):
            at_ms = UNSET
        else:
            at_ms = self.at_ms

        client_request_id: None | str | Unset
        if isinstance(self.client_request_id, Unset):
            client_request_id = UNSET
        else:
            client_request_id = self.client_request_id

        operation_id: None | str | Unset
        if isinstance(self.operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = self.operation_id

        trace_id: None | str | Unset
        if isinstance(self.trace_id, Unset):
            trace_id = UNSET
        else:
            trace_id = self.trace_id

        unconditional: bool | None | Unset
        if isinstance(self.unconditional, Unset):
            unconditional = UNSET
        else:
            unconditional = self.unconditional

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["action"] = action
        field_dict["chain"] = chain
        field_dict["config_generation"] = config_generation
        field_dict["data"] = data
        field_dict["hash"] = hash_
        field_dict["idempotency_key"] = idempotency_key
        field_dict["instance"] = instance
        field_dict["kind"] = kind
        field_dict["message"] = message
        field_dict["outcome"] = outcome
        field_dict["prev_hash"] = prev_hash
        field_dict["principal"] = principal
        field_dict["request_id"] = request_id
        field_dict["resource"] = resource
        field_dict["sections_changed"] = sections_changed
        field_dict["seq"] = seq
        field_dict["severity"] = severity
        field_dict["ts"] = ts
        if not isinstance(scheme, Unset):
            field_dict["scheme"] = scheme
        if not isinstance(at_ms, Unset):
            field_dict["at_ms"] = at_ms
        if not isinstance(client_request_id, Unset):
            field_dict["client_request_id"] = client_request_id
        if not isinstance(operation_id, Unset):
            field_dict["operation_id"] = operation_id
        if not isinstance(trace_id, Unset):
            field_dict["trace_id"] = trace_id
        if not isinstance(unconditional, Unset):
            field_dict["unconditional"] = unconditional

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditEntry.from_dict requires a mapping")
        d = dict(src_dict)
        action = d.pop("action")
        if not isinstance(action, str):
            raise TypeError("Expected a string for action")

        chain = d.pop("chain")
        if not isinstance(chain, str):
            raise TypeError("Expected a string for chain")

        config_generation = _parse_config_generation(d.pop("config_generation"))

        data = AuditData.from_dict(d.pop("data"))

        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")

        idempotency_key = _parse_idempotency_key(d.pop("idempotency_key"))

        instance = _parse_instance(d.pop("instance"))

        kind = _parse_kind(d.pop("kind"))

        message = d.pop("message")
        if not isinstance(message, str):
            raise TypeError("Expected a string for message")

        outcome = d.pop("outcome")
        if not isinstance(outcome, str):
            raise TypeError("Expected a string for outcome")

        prev_hash = d.pop("prev_hash")
        if not isinstance(prev_hash, str):
            raise TypeError("Expected a string for prev_hash")

        principal = d.pop("principal")
        if not isinstance(principal, str):
            raise TypeError("Expected a string for principal")

        request_id = _parse_request_id(d.pop("request_id"))

        resource = d.pop("resource")
        if not isinstance(resource, str):
            raise TypeError("Expected a string for resource")

        if "scheme" not in d:
            scheme = UNSET
        else:
            scheme = d.pop("scheme")
        if not isinstance(scheme, Unset):
            if not isinstance(scheme, int) or isinstance(scheme, bool):
                raise TypeError("Expected an integer for scheme")
            if scheme < 0:
                raise ValueError("scheme must be >= 0")
            if scheme > 255:
                raise ValueError("scheme must be <= 255")

        _sections_changed = d.pop("sections_changed")
        if not isinstance(_sections_changed, list):
            raise TypeError("Expected a list for sections_changed")
        if not all(isinstance(item, str) for item in _sections_changed):
            raise TypeError("Invalid list element for sections_changed")
        sections_changed = cast("list[str]", _sections_changed)

        seq = d.pop("seq")
        if not isinstance(seq, int) or isinstance(seq, bool):
            raise TypeError("Expected an integer for seq")
        if seq < 0:
            raise ValueError("seq must be >= 0")
        if seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")

        severity = d.pop("severity")
        if not isinstance(severity, str):
            raise TypeError("Expected a string for severity")

        ts = d.pop("ts")
        if not isinstance(ts, int) or isinstance(ts, bool):
            raise TypeError("Expected an integer for ts")
        if ts < 0:
            raise ValueError("ts must be >= 0")
        if ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")

        at_ms = _parse_at_ms(d.pop("at_ms", UNSET))

        if not isinstance(at_ms, Unset) and at_ms is not None:
            if not isinstance(at_ms, int) or isinstance(at_ms, bool):
                raise TypeError("Expected an integer for at_ms")
            if at_ms < 0:
                raise ValueError("at_ms must be >= 0")
            if at_ms > 18446744073709551615:
                raise ValueError("at_ms must be <= 18446744073709551615")

        client_request_id = _parse_client_request_id(d.pop("client_request_id", UNSET))

        operation_id = _parse_operation_id(d.pop("operation_id", UNSET))

        trace_id = _parse_trace_id(d.pop("trace_id", UNSET))

        unconditional = _parse_unconditional(d.pop("unconditional", UNSET))

        if cls is AuditEntry:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_entry = cls(
                action,
                config_generation,
                data,
                hash_,
                idempotency_key,
                instance,
                kind,
                outcome,
                prev_hash,
                principal,
                request_id,
                resource,
                sections_changed,
                seq,
                ts,
                chain,
                message,
                scheme,
                severity,
                at_ms,
                client_request_id,
                operation_id,
                trace_id,
                unconditional,
            )
        else:
            audit_entry = cls(
                action=action,
                chain=chain,
                config_generation=config_generation,
                data=data,
                hash_=hash_,
                idempotency_key=idempotency_key,
                instance=instance,
                kind=kind,
                message=message,
                outcome=outcome,
                prev_hash=prev_hash,
                principal=principal,
                request_id=request_id,
                resource=resource,
                scheme=scheme,
                sections_changed=sections_changed,
                seq=seq,
                severity=severity,
                ts=ts,
                at_ms=at_ms,
                client_request_id=client_request_id,
                operation_id=operation_id,
                trace_id=trace_id,
                unconditional=unconditional,
            )

        if d or cls is not AuditEntry:
            audit_entry.additional_properties = d
        return audit_entry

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
from ..models.audit_data import AuditData
