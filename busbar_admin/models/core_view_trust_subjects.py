from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.core_view_trust_subjects_state import CoreViewTrustSubjectsState
from ..types import to_standard_json

T = TypeVar("T", bound="CoreViewTrustSubjects")


def _parse_approved(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for approved")
    return cast("None | str", data)


def _parse_item(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for item")
    return cast("None | str", data)


def _parse_last_checked_ms(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for last_checked_ms")
    return cast("int | None", data)


def _parse_last_drift_ms(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for last_drift_ms")
    return cast("int | None", data)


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


def _parse_seen(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for seen")
    return cast("None | str", data)


@_attrs_define(repr=False)
class CoreViewTrustSubjects:
    """One `subjects` row.

    Attributes:
        approved (None | str): What it is approved at.
        confirmed (bool):
        counterparty (str):
        demoted_items (int):
        drift_observations (int):
        instance (str):
        item (None | str): `null` on a counterparty row.
        key (str): `<instance>/<counterparty>[/<item>]`: what `POST /trust/approve` and `/revoke` name.
        last_checked_ms (int | None):
        last_drift_ms (int | None):
        pending (bool):
        pin_fingerprint (None | str):
        pin_mechanism (None | str):
        pin_peer_key (bool | None):
        pin_root (bool | None):
        quarantined (bool):
        recovery_backoff_ms (int):
        revoked (bool):
        seen (None | str): What it was last sighted at: the digest an operator reviews before deciding.
        state (CoreViewTrustSubjectsState):
        ttl_ms (int):
    """

    approved: None | str

    confirmed: bool

    counterparty: str

    demoted_items: int

    drift_observations: int

    instance: str

    item: None | str

    key: str

    last_checked_ms: int | None

    last_drift_ms: int | None

    pending: bool

    pin_fingerprint: None | str

    pin_mechanism: None | str

    pin_peer_key: bool | None

    pin_root: bool | None

    quarantined: bool

    recovery_backoff_ms: int

    revoked: bool

    seen: None | str

    state: CoreViewTrustSubjectsState

    ttl_ms: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.demoted_items, int) or isinstance(self.demoted_items, bool):
            raise TypeError("Expected an integer for demoted_items")
        if self.demoted_items < 0:
            raise ValueError("demoted_items must be >= 0")
        if self.demoted_items > 18446744073709551615:
            raise ValueError("demoted_items must be <= 18446744073709551615")
        if not isinstance(self.drift_observations, int) or isinstance(self.drift_observations, bool):
            raise TypeError("Expected an integer for drift_observations")
        if self.drift_observations < 0:
            raise ValueError("drift_observations must be >= 0")
        if self.drift_observations > 18446744073709551615:
            raise ValueError("drift_observations must be <= 18446744073709551615")
        if self.last_checked_ms is not None:
            if not isinstance(self.last_checked_ms, int) or isinstance(self.last_checked_ms, bool):
                raise TypeError("Expected an integer for last_checked_ms")
            if self.last_checked_ms < 0:
                raise ValueError("last_checked_ms must be >= 0")
            if self.last_checked_ms > 18446744073709551615:
                raise ValueError("last_checked_ms must be <= 18446744073709551615")
        if self.last_drift_ms is not None:
            if not isinstance(self.last_drift_ms, int) or isinstance(self.last_drift_ms, bool):
                raise TypeError("Expected an integer for last_drift_ms")
            if self.last_drift_ms < 0:
                raise ValueError("last_drift_ms must be >= 0")
            if self.last_drift_ms > 18446744073709551615:
                raise ValueError("last_drift_ms must be <= 18446744073709551615")
        if not isinstance(self.recovery_backoff_ms, int) or isinstance(self.recovery_backoff_ms, bool):
            raise TypeError("Expected an integer for recovery_backoff_ms")
        if self.recovery_backoff_ms < 0:
            raise ValueError("recovery_backoff_ms must be >= 0")
        if self.recovery_backoff_ms > 18446744073709551615:
            raise ValueError("recovery_backoff_ms must be <= 18446744073709551615")
        if not isinstance(self.ttl_ms, int) or isinstance(self.ttl_ms, bool):
            raise TypeError("Expected an integer for ttl_ms")
        if self.ttl_ms < 0:
            raise ValueError("ttl_ms must be >= 0")
        if self.ttl_ms > 18446744073709551615:
            raise ValueError("ttl_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        approved: None | str
        approved = self.approved

        confirmed = self.confirmed

        counterparty = self.counterparty

        if not isinstance(self.demoted_items, int) or isinstance(self.demoted_items, bool):
            raise TypeError("Expected an integer for demoted_items")
        if self.demoted_items < 0:
            raise ValueError("demoted_items must be >= 0")
        if self.demoted_items > 18446744073709551615:
            raise ValueError("demoted_items must be <= 18446744073709551615")
        demoted_items = self.demoted_items

        if not isinstance(self.drift_observations, int) or isinstance(self.drift_observations, bool):
            raise TypeError("Expected an integer for drift_observations")
        if self.drift_observations < 0:
            raise ValueError("drift_observations must be >= 0")
        if self.drift_observations > 18446744073709551615:
            raise ValueError("drift_observations must be <= 18446744073709551615")
        drift_observations = self.drift_observations

        instance = self.instance

        item: None | str
        item = self.item

        key = self.key

        if self.last_checked_ms is not None:
            if not isinstance(self.last_checked_ms, int) or isinstance(self.last_checked_ms, bool):
                raise TypeError("Expected an integer for last_checked_ms")
            if self.last_checked_ms < 0:
                raise ValueError("last_checked_ms must be >= 0")
            if self.last_checked_ms > 18446744073709551615:
                raise ValueError("last_checked_ms must be <= 18446744073709551615")
        last_checked_ms: int | None
        last_checked_ms = self.last_checked_ms

        if self.last_drift_ms is not None:
            if not isinstance(self.last_drift_ms, int) or isinstance(self.last_drift_ms, bool):
                raise TypeError("Expected an integer for last_drift_ms")
            if self.last_drift_ms < 0:
                raise ValueError("last_drift_ms must be >= 0")
            if self.last_drift_ms > 18446744073709551615:
                raise ValueError("last_drift_ms must be <= 18446744073709551615")
        last_drift_ms: int | None
        last_drift_ms = self.last_drift_ms

        pending = self.pending

        pin_fingerprint: None | str
        pin_fingerprint = self.pin_fingerprint

        pin_mechanism: None | str
        pin_mechanism = self.pin_mechanism

        pin_peer_key: bool | None
        pin_peer_key = self.pin_peer_key

        pin_root: bool | None
        pin_root = self.pin_root

        quarantined = self.quarantined

        if not isinstance(self.recovery_backoff_ms, int) or isinstance(self.recovery_backoff_ms, bool):
            raise TypeError("Expected an integer for recovery_backoff_ms")
        if self.recovery_backoff_ms < 0:
            raise ValueError("recovery_backoff_ms must be >= 0")
        if self.recovery_backoff_ms > 18446744073709551615:
            raise ValueError("recovery_backoff_ms must be <= 18446744073709551615")
        recovery_backoff_ms = self.recovery_backoff_ms

        revoked = self.revoked

        seen: None | str
        seen = self.seen

        state = self.state.value

        if not isinstance(self.ttl_ms, int) or isinstance(self.ttl_ms, bool):
            raise TypeError("Expected an integer for ttl_ms")
        if self.ttl_ms < 0:
            raise ValueError("ttl_ms must be >= 0")
        if self.ttl_ms > 18446744073709551615:
            raise ValueError("ttl_ms must be <= 18446744073709551615")
        ttl_ms = self.ttl_ms

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["approved"] = approved
        field_dict["confirmed"] = confirmed
        field_dict["counterparty"] = counterparty
        field_dict["demoted_items"] = demoted_items
        field_dict["drift_observations"] = drift_observations
        field_dict["instance"] = instance
        field_dict["item"] = item
        field_dict["key"] = key
        field_dict["last_checked_ms"] = last_checked_ms
        field_dict["last_drift_ms"] = last_drift_ms
        field_dict["pending"] = pending
        field_dict["pin_fingerprint"] = pin_fingerprint
        field_dict["pin_mechanism"] = pin_mechanism
        field_dict["pin_peer_key"] = pin_peer_key
        field_dict["pin_root"] = pin_root
        field_dict["quarantined"] = quarantined
        field_dict["recovery_backoff_ms"] = recovery_backoff_ms
        field_dict["revoked"] = revoked
        field_dict["seen"] = seen
        field_dict["state"] = state
        field_dict["ttl_ms"] = ttl_ms

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreViewTrustSubjects.from_dict requires a mapping")
        d = dict(src_dict)

        approved = _parse_approved(d.pop("approved"))

        confirmed = d.pop("confirmed")
        if not isinstance(confirmed, bool):
            raise TypeError("Expected a boolean for confirmed")

        counterparty = d.pop("counterparty")
        if not isinstance(counterparty, str):
            raise TypeError("Expected a string for counterparty")

        demoted_items = d.pop("demoted_items")
        if not isinstance(demoted_items, int) or isinstance(demoted_items, bool):
            raise TypeError("Expected an integer for demoted_items")
        if demoted_items < 0:
            raise ValueError("demoted_items must be >= 0")
        if demoted_items > 18446744073709551615:
            raise ValueError("demoted_items must be <= 18446744073709551615")

        drift_observations = d.pop("drift_observations")
        if not isinstance(drift_observations, int) or isinstance(drift_observations, bool):
            raise TypeError("Expected an integer for drift_observations")
        if drift_observations < 0:
            raise ValueError("drift_observations must be >= 0")
        if drift_observations > 18446744073709551615:
            raise ValueError("drift_observations must be <= 18446744073709551615")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        item = _parse_item(d.pop("item"))

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        last_checked_ms = _parse_last_checked_ms(d.pop("last_checked_ms"))

        if last_checked_ms is not None:
            if not isinstance(last_checked_ms, int) or isinstance(last_checked_ms, bool):
                raise TypeError("Expected an integer for last_checked_ms")
            if last_checked_ms < 0:
                raise ValueError("last_checked_ms must be >= 0")
            if last_checked_ms > 18446744073709551615:
                raise ValueError("last_checked_ms must be <= 18446744073709551615")

        last_drift_ms = _parse_last_drift_ms(d.pop("last_drift_ms"))

        if last_drift_ms is not None:
            if not isinstance(last_drift_ms, int) or isinstance(last_drift_ms, bool):
                raise TypeError("Expected an integer for last_drift_ms")
            if last_drift_ms < 0:
                raise ValueError("last_drift_ms must be >= 0")
            if last_drift_ms > 18446744073709551615:
                raise ValueError("last_drift_ms must be <= 18446744073709551615")

        pending = d.pop("pending")
        if not isinstance(pending, bool):
            raise TypeError("Expected a boolean for pending")

        pin_fingerprint = _parse_pin_fingerprint(d.pop("pin_fingerprint"))

        pin_mechanism = _parse_pin_mechanism(d.pop("pin_mechanism"))

        pin_peer_key = _parse_pin_peer_key(d.pop("pin_peer_key"))

        pin_root = _parse_pin_root(d.pop("pin_root"))

        quarantined = d.pop("quarantined")
        if not isinstance(quarantined, bool):
            raise TypeError("Expected a boolean for quarantined")

        recovery_backoff_ms = d.pop("recovery_backoff_ms")
        if not isinstance(recovery_backoff_ms, int) or isinstance(recovery_backoff_ms, bool):
            raise TypeError("Expected an integer for recovery_backoff_ms")
        if recovery_backoff_ms < 0:
            raise ValueError("recovery_backoff_ms must be >= 0")
        if recovery_backoff_ms > 18446744073709551615:
            raise ValueError("recovery_backoff_ms must be <= 18446744073709551615")

        revoked = d.pop("revoked")
        if not isinstance(revoked, bool):
            raise TypeError("Expected a boolean for revoked")

        seen = _parse_seen(d.pop("seen"))

        state = CoreViewTrustSubjectsState(d.pop("state"))

        ttl_ms = d.pop("ttl_ms")
        if not isinstance(ttl_ms, int) or isinstance(ttl_ms, bool):
            raise TypeError("Expected an integer for ttl_ms")
        if ttl_ms < 0:
            raise ValueError("ttl_ms must be >= 0")
        if ttl_ms > 18446744073709551615:
            raise ValueError("ttl_ms must be <= 18446744073709551615")

        if cls is CoreViewTrustSubjects:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            core_view_trust_subjects = cls(
                approved,
                confirmed,
                counterparty,
                demoted_items,
                drift_observations,
                instance,
                item,
                key,
                last_checked_ms,
                last_drift_ms,
                pending,
                pin_fingerprint,
                pin_mechanism,
                pin_peer_key,
                pin_root,
                quarantined,
                recovery_backoff_ms,
                revoked,
                seen,
                state,
                ttl_ms,
            )
        else:
            core_view_trust_subjects = cls(
                approved=approved,
                confirmed=confirmed,
                counterparty=counterparty,
                demoted_items=demoted_items,
                drift_observations=drift_observations,
                instance=instance,
                item=item,
                key=key,
                last_checked_ms=last_checked_ms,
                last_drift_ms=last_drift_ms,
                pending=pending,
                pin_fingerprint=pin_fingerprint,
                pin_mechanism=pin_mechanism,
                pin_peer_key=pin_peer_key,
                pin_root=pin_root,
                quarantined=quarantined,
                recovery_backoff_ms=recovery_backoff_ms,
                revoked=revoked,
                seen=seen,
                state=state,
                ttl_ms=ttl_ms,
            )

        if d or cls is not CoreViewTrustSubjects:
            core_view_trust_subjects.additional_properties = d
        return core_view_trust_subjects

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
