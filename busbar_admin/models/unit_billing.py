from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.billing_era import BillingEra
    from ..models.billing_fee import BillingFee
    from ..models.billing_partition import BillingPartition


T = TypeVar("T", bound="UnitBilling")


def _parse_final_target(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for final_target")
    return cast("int | None", data)


def _parse_logical_preparation(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for logical_preparation")
    return cast("int | None", data)


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


def _parse_session_provider(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for session_provider")
    return cast("None | str", data)


@_attrs_define(repr=False)
class UnitBilling:
    """Full selected billing provenance from one signed immutable unit revision.

    Attributes:
        caller_bytes_committed (bool): Captured caller write evidence.
        dispatched (int): Number of committed dispatches, distinct from diagnostic attempts_total.
        disposition (str): `end`, `failed`, `cancel` or `recovered_running`.
        era (BillingEra): Exact captured monetary era; an absent entry remains unknown.
        far_end_answered (bool): Captured far-end response evidence.
        fee (BillingFee): The single logical fee, whose ownership is independent of the delivered target.
        final_target (int | None): Actual delivered preparation ordinal, if any.
        logical_preparation (int | None): Logical request's delivered preparation, if any.
        logical_request (str): `none`, `host_origin` or `delivered_preparation`.
        partitions (list[BillingPartition]): Complete ordered partitions.
        reason (None | str): Captured cancellation reason, if any.
        request_set (str): Original request member set of the plane's declared root term (wire name pinned by the
            stored record contract).
        revision (str): Accepted revision as exact decimal text.
        routing_generation (str): Original routing generation as exact decimal text.
        session_instance (str): Original host instance, present even with no session quantities.
        session_lane (str): Original qualified host lane.
        session_provider (None | str): Actual original host provider, if any.
        version (int): Extension version, currently 1.
    """

    caller_bytes_committed: bool

    dispatched: int

    disposition: str

    era: BillingEra

    far_end_answered: bool

    fee: BillingFee

    final_target: int | None

    logical_preparation: int | None

    logical_request: str

    partitions: list[BillingPartition]

    reason: None | str

    request_set: str

    revision: str

    routing_generation: str

    session_instance: str

    session_lane: str

    session_provider: None | str

    version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.dispatched, int) or isinstance(self.dispatched, bool):
            raise TypeError("Expected an integer for dispatched")
        if self.dispatched < 0:
            raise ValueError("dispatched must be >= 0")
        if self.dispatched > 4294967295:
            raise ValueError("dispatched must be <= 4294967295")
        if self.final_target is not None:
            if not isinstance(self.final_target, int) or isinstance(self.final_target, bool):
                raise TypeError("Expected an integer for final_target")
            if self.final_target < 0:
                raise ValueError("final_target must be >= 0")
            if self.final_target > 4294967295:
                raise ValueError("final_target must be <= 4294967295")
        if self.logical_preparation is not None:
            if not isinstance(self.logical_preparation, int) or isinstance(self.logical_preparation, bool):
                raise TypeError("Expected an integer for logical_preparation")
            if self.logical_preparation < 0:
                raise ValueError("logical_preparation must be >= 0")
            if self.logical_preparation > 4294967295:
                raise ValueError("logical_preparation must be <= 4294967295")
        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 4294967295:
            raise ValueError("version must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        caller_bytes_committed = self.caller_bytes_committed

        if not isinstance(self.dispatched, int) or isinstance(self.dispatched, bool):
            raise TypeError("Expected an integer for dispatched")
        if self.dispatched < 0:
            raise ValueError("dispatched must be >= 0")
        if self.dispatched > 4294967295:
            raise ValueError("dispatched must be <= 4294967295")
        dispatched = self.dispatched

        disposition = self.disposition

        era = self.era.to_dict()

        far_end_answered = self.far_end_answered

        fee = self.fee.to_dict()

        if self.final_target is not None:
            if not isinstance(self.final_target, int) or isinstance(self.final_target, bool):
                raise TypeError("Expected an integer for final_target")
            if self.final_target < 0:
                raise ValueError("final_target must be >= 0")
            if self.final_target > 4294967295:
                raise ValueError("final_target must be <= 4294967295")
        final_target: int | None
        final_target = self.final_target

        if self.logical_preparation is not None:
            if not isinstance(self.logical_preparation, int) or isinstance(self.logical_preparation, bool):
                raise TypeError("Expected an integer for logical_preparation")
            if self.logical_preparation < 0:
                raise ValueError("logical_preparation must be >= 0")
            if self.logical_preparation > 4294967295:
                raise ValueError("logical_preparation must be <= 4294967295")
        logical_preparation: int | None
        logical_preparation = self.logical_preparation

        logical_request = self.logical_request

        partitions = [partitions_item_data.to_dict() for partitions_item_data in self.partitions]

        reason: None | str
        reason = self.reason

        request_set = self.request_set

        revision = self.revision

        routing_generation = self.routing_generation

        session_instance = self.session_instance

        session_lane = self.session_lane

        session_provider: None | str
        session_provider = self.session_provider

        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 4294967295:
            raise ValueError("version must be <= 4294967295")
        version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["caller_bytes_committed"] = caller_bytes_committed
        field_dict["dispatched"] = dispatched
        field_dict["disposition"] = disposition
        field_dict["era"] = era
        field_dict["far_end_answered"] = far_end_answered
        field_dict["fee"] = fee
        field_dict["final_target"] = final_target
        field_dict["logical_preparation"] = logical_preparation
        field_dict["logical_request"] = logical_request
        field_dict["partitions"] = partitions
        field_dict["reason"] = reason
        field_dict["request_set"] = request_set
        field_dict["revision"] = revision
        field_dict["routing_generation"] = routing_generation
        field_dict["session_instance"] = session_instance
        field_dict["session_lane"] = session_lane
        field_dict["session_provider"] = session_provider
        field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitBilling.from_dict requires a mapping")
        d = dict(src_dict)
        caller_bytes_committed = d.pop("caller_bytes_committed")
        if not isinstance(caller_bytes_committed, bool):
            raise TypeError("Expected a boolean for caller_bytes_committed")

        dispatched = d.pop("dispatched")
        if not isinstance(dispatched, int) or isinstance(dispatched, bool):
            raise TypeError("Expected an integer for dispatched")
        if dispatched < 0:
            raise ValueError("dispatched must be >= 0")
        if dispatched > 4294967295:
            raise ValueError("dispatched must be <= 4294967295")

        disposition = d.pop("disposition")
        if not isinstance(disposition, str):
            raise TypeError("Expected a string for disposition")

        era = BillingEra.from_dict(d.pop("era"))

        far_end_answered = d.pop("far_end_answered")
        if not isinstance(far_end_answered, bool):
            raise TypeError("Expected a boolean for far_end_answered")

        fee = BillingFee.from_dict(d.pop("fee"))

        final_target = _parse_final_target(d.pop("final_target"))

        if final_target is not None:
            if not isinstance(final_target, int) or isinstance(final_target, bool):
                raise TypeError("Expected an integer for final_target")
            if final_target < 0:
                raise ValueError("final_target must be >= 0")
            if final_target > 4294967295:
                raise ValueError("final_target must be <= 4294967295")

        logical_preparation = _parse_logical_preparation(d.pop("logical_preparation"))

        if logical_preparation is not None:
            if not isinstance(logical_preparation, int) or isinstance(logical_preparation, bool):
                raise TypeError("Expected an integer for logical_preparation")
            if logical_preparation < 0:
                raise ValueError("logical_preparation must be >= 0")
            if logical_preparation > 4294967295:
                raise ValueError("logical_preparation must be <= 4294967295")

        logical_request = d.pop("logical_request")
        if not isinstance(logical_request, str):
            raise TypeError("Expected a string for logical_request")

        _partitions = d.pop("partitions")
        if not isinstance(_partitions, list):
            raise TypeError("Expected a list for partitions")
        partitions = [BillingPartition.from_dict(partitions_item_data) for partitions_item_data in _partitions]

        reason = _parse_reason(d.pop("reason"))

        request_set = d.pop("request_set")
        if not isinstance(request_set, str):
            raise TypeError("Expected a string for request_set")

        revision = d.pop("revision")
        if not isinstance(revision, str):
            raise TypeError("Expected a string for revision")

        routing_generation = d.pop("routing_generation")
        if not isinstance(routing_generation, str):
            raise TypeError("Expected a string for routing_generation")

        session_instance = d.pop("session_instance")
        if not isinstance(session_instance, str):
            raise TypeError("Expected a string for session_instance")

        session_lane = d.pop("session_lane")
        if not isinstance(session_lane, str):
            raise TypeError("Expected a string for session_lane")

        session_provider = _parse_session_provider(d.pop("session_provider"))

        version = d.pop("version")
        if not isinstance(version, int) or isinstance(version, bool):
            raise TypeError("Expected an integer for version")
        if version < 0:
            raise ValueError("version must be >= 0")
        if version > 4294967295:
            raise ValueError("version must be <= 4294967295")

        if cls is UnitBilling:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_billing = cls(
                caller_bytes_committed,
                dispatched,
                disposition,
                era,
                far_end_answered,
                fee,
                final_target,
                logical_preparation,
                logical_request,
                partitions,
                reason,
                request_set,
                revision,
                routing_generation,
                session_instance,
                session_lane,
                session_provider,
                version,
            )
        else:
            unit_billing = cls(
                caller_bytes_committed=caller_bytes_committed,
                dispatched=dispatched,
                disposition=disposition,
                era=era,
                far_end_answered=far_end_answered,
                fee=fee,
                final_target=final_target,
                logical_preparation=logical_preparation,
                logical_request=logical_request,
                partitions=partitions,
                reason=reason,
                request_set=request_set,
                revision=revision,
                routing_generation=routing_generation,
                session_instance=session_instance,
                session_lane=session_lane,
                session_provider=session_provider,
                version=version,
            )

        if d or cls is not UnitBilling:
            unit_billing.additional_properties = d
        return unit_billing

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
from ..models.billing_era import BillingEra
from ..models.billing_fee import BillingFee
from ..models.billing_partition import BillingPartition
