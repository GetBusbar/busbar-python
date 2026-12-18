from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CoreViewTrustRulings")


def _parse_approved(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for approved")
    return cast("None | str", data)


def _parse_decided_by(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for decided_by")
    return cast("None | str", data)


def _parse_decided_by_kind(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for decided_by_kind")
    return cast("None | str", data)


def _parse_decided_ms(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for decided_ms")
    return cast("int | None", data)


def _parse_instance(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for instance")
    return cast("None | str", data)


def _parse_item(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for item")
    return cast("None | str", data)


def _parse_operation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for operation")
    return cast("None | str", data)


def _parse_pin_fingerprint(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for pin_fingerprint")
    return cast("None | str", data)


def _parse_pin_mechanism(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for pin_mechanism")
    return cast("None | str", data)


def _parse_pin_peer_key(data: object) -> bool | None:
    if data is None:
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for pin_peer_key")
    return cast("bool | None", data)


def _parse_pin_root(data: object) -> bool | None:
    if data is None:
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for pin_root")
    return cast("bool | None", data)


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


def _parse_via_instance(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for via_instance")
    return cast("None | str", data)


@_attrs_define(repr=False)
class CoreViewTrustRulings:
    """One `rulings` row: a kept ruling, a kernel demotion, or a kept quarantine.

    Attributes:
        approved (None | str):
        counterparty (str):
        decided_by (None | str):
        decided_by_kind (None | str): `principal`, `instance` or `kernel`; `null` for a row kept before the field
            existed.
        decided_ms (int | None):
        decision (str): `approved`, `revoked`, `demoted` or `quarantined`.
        instance (None | str):
        item (None | str):
        key (str):
        operation (None | str): The deciding request's `Idempotency-Key`.
        pin_fingerprint (None | str):
        pin_mechanism (None | str):
        pin_peer_key (bool | None):
        pin_root (bool | None):
        reason (None | str):
        row_kind (str): `ruling`, `demotion` or `quarantine`.
        via_instance (None | str):
    """

    approved: None | str

    counterparty: str

    decided_by: None | str

    decided_by_kind: None | str

    decided_ms: int | None

    decision: str

    instance: None | str

    item: None | str

    key: str

    operation: None | str

    pin_fingerprint: None | str

    pin_mechanism: None | str

    pin_peer_key: bool | None

    pin_root: bool | None

    reason: None | str

    row_kind: str

    via_instance: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.decided_ms is not None:
            if not isinstance(self.decided_ms, int) or isinstance(self.decided_ms, bool):
                raise TypeError("Expected an integer for decided_ms")
            if self.decided_ms < 0:
                raise ValueError("decided_ms must be >= 0")
            if self.decided_ms > 18446744073709551615:
                raise ValueError("decided_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        approved: None | str
        approved = self.approved

        counterparty = self.counterparty

        decided_by: None | str
        decided_by = self.decided_by

        decided_by_kind: None | str
        decided_by_kind = self.decided_by_kind

        if self.decided_ms is not None:
            if not isinstance(self.decided_ms, int) or isinstance(self.decided_ms, bool):
                raise TypeError("Expected an integer for decided_ms")
            if self.decided_ms < 0:
                raise ValueError("decided_ms must be >= 0")
            if self.decided_ms > 18446744073709551615:
                raise ValueError("decided_ms must be <= 18446744073709551615")
        decided_ms: int | None
        decided_ms = self.decided_ms

        decision = self.decision

        instance: None | str
        instance = self.instance

        item: None | str
        item = self.item

        key = self.key

        operation: None | str
        operation = self.operation

        pin_fingerprint: None | str
        pin_fingerprint = self.pin_fingerprint

        pin_mechanism: None | str
        pin_mechanism = self.pin_mechanism

        pin_peer_key: bool | None
        pin_peer_key = self.pin_peer_key

        pin_root: bool | None
        pin_root = self.pin_root

        reason: None | str
        reason = self.reason

        row_kind = self.row_kind

        via_instance: None | str
        via_instance = self.via_instance

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["approved"] = approved
        field_dict["counterparty"] = counterparty
        field_dict["decided_by"] = decided_by
        field_dict["decided_by_kind"] = decided_by_kind
        field_dict["decided_ms"] = decided_ms
        field_dict["decision"] = decision
        field_dict["instance"] = instance
        field_dict["item"] = item
        field_dict["key"] = key
        field_dict["operation"] = operation
        field_dict["pin_fingerprint"] = pin_fingerprint
        field_dict["pin_mechanism"] = pin_mechanism
        field_dict["pin_peer_key"] = pin_peer_key
        field_dict["pin_root"] = pin_root
        field_dict["reason"] = reason
        field_dict["row_kind"] = row_kind
        field_dict["via_instance"] = via_instance

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreViewTrustRulings.from_dict requires a mapping")
        d = dict(src_dict)

        approved = _parse_approved(d.pop("approved"))

        counterparty = d.pop("counterparty")
        if not isinstance(counterparty, str):
            raise TypeError("Expected a string for counterparty")

        decided_by = _parse_decided_by(d.pop("decided_by"))

        decided_by_kind = _parse_decided_by_kind(d.pop("decided_by_kind"))

        decided_ms = _parse_decided_ms(d.pop("decided_ms"))

        if decided_ms is not None:
            if not isinstance(decided_ms, int) or isinstance(decided_ms, bool):
                raise TypeError("Expected an integer for decided_ms")
            if decided_ms < 0:
                raise ValueError("decided_ms must be >= 0")
            if decided_ms > 18446744073709551615:
                raise ValueError("decided_ms must be <= 18446744073709551615")

        decision = d.pop("decision")
        if not isinstance(decision, str):
            raise TypeError("Expected a string for decision")

        instance = _parse_instance(d.pop("instance"))

        item = _parse_item(d.pop("item"))

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        operation = _parse_operation(d.pop("operation"))

        pin_fingerprint = _parse_pin_fingerprint(d.pop("pin_fingerprint"))

        pin_mechanism = _parse_pin_mechanism(d.pop("pin_mechanism"))

        pin_peer_key = _parse_pin_peer_key(d.pop("pin_peer_key"))

        pin_root = _parse_pin_root(d.pop("pin_root"))

        reason = _parse_reason(d.pop("reason"))

        row_kind = d.pop("row_kind")
        if not isinstance(row_kind, str):
            raise TypeError("Expected a string for row_kind")

        via_instance = _parse_via_instance(d.pop("via_instance"))

        if cls is CoreViewTrustRulings:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            core_view_trust_rulings = cls(
                approved,
                counterparty,
                decided_by,
                decided_by_kind,
                decided_ms,
                decision,
                instance,
                item,
                key,
                operation,
                pin_fingerprint,
                pin_mechanism,
                pin_peer_key,
                pin_root,
                reason,
                row_kind,
                via_instance,
            )
        else:
            core_view_trust_rulings = cls(
                approved=approved,
                counterparty=counterparty,
                decided_by=decided_by,
                decided_by_kind=decided_by_kind,
                decided_ms=decided_ms,
                decision=decision,
                instance=instance,
                item=item,
                key=key,
                operation=operation,
                pin_fingerprint=pin_fingerprint,
                pin_mechanism=pin_mechanism,
                pin_peer_key=pin_peer_key,
                pin_root=pin_root,
                reason=reason,
                row_kind=row_kind,
                via_instance=via_instance,
            )

        if d or cls is not CoreViewTrustRulings:
            core_view_trust_rulings.additional_properties = d
        return core_view_trust_rulings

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
