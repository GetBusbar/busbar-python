from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.unit_attempt import UnitAttempt
    from ..models.unit_billing import UnitBilling
    from ..models.unit_delegate import UnitDelegate
    from ..models.unit_delivery import UnitDelivery
    from ..models.unit_minted_via import UnitMintedVia
    from ..models.unit_reason import UnitReason
    from ..models.unit_record_attributes import UnitRecordAttributes
    from ..models.unit_record_labels import UnitRecordLabels
    from ..models.unit_timing import UnitTiming
    from ..models.unit_usage import UnitUsage


T = TypeVar("T", bound="UnitRecord")


def _parse_category(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for category")
    return cast("None | str", data)


def _parse_delegate(data: object) -> None | UnitDelegate:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "id" in data
            and "chain" in data
            and "exp" in data
            and "audience" in data
            and "ceiling" in data
            and "scope_digest" in data
        ):
            delegate_type_0 = UnitDelegate.from_dict(data)

            return delegate_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for delegate") from _last_err
    raise ValueError("Invalid value for delegate")


def _parse_delivery(data: object) -> None | UnitDelivery:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "state" in data and "reason" in data and "body_bytes" in data:
            delivery_type_0 = UnitDelivery.from_dict(data)

            return delivery_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for delivery") from _last_err
    raise ValueError("Invalid value for delivery")


def _parse_group(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for group")
    return cast("None | str", data)


def _parse_instance(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for instance")
    return cast("None | str", data)


def _parse_key(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for key")
    return cast("None | str", data)


def _parse_kind(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for kind")
    return cast("None | str", data)


def _parse_minted_via(data: object) -> None | UnitMintedVia:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "issuer" in data and "client" in data:
            minted_via_type_0 = UnitMintedVia.from_dict(data)

            return minted_via_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for minted_via") from _last_err
    raise ValueError("Invalid value for minted_via")


def _parse_priced_by(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for priced_by")
    return cast("None | str", data)


def _parse_provider(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for provider")
    return cast("None | str", data)


def _parse_rate_card_version(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for rate_card_version")
    return cast("None | str", data)


def _parse_reason(data: object) -> None | UnitReason:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "stage" in data and "code" in data and "class" in data:
            reason_type_0 = UnitReason.from_dict(data)

            return reason_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for reason") from _last_err
    raise ValueError("Invalid value for reason")


def _parse_spend_micros(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for spend_micros")
    return cast("None | str", data)


def _parse_status(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for status")
    return cast("int | None", data)


def _parse_target(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for target")
    return cast("None | str", data)


def _parse_timing(data: object) -> None | UnitTiming:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "ttft_us" in data and "total_us" in data and "queue_us" in data:
            timing_type_0 = UnitTiming.from_dict(data)

            return timing_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for timing") from _last_err
    raise ValueError("Invalid value for timing")


def _parse_unit(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for unit")
    return cast("None | str", data)


def _parse_user(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for user")
    return cast("None | str", data)


def _parse_billing(data: object) -> None | UnitBilling | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "version" in data
            and "revision" in data
            and "request_set" in data
            and "routing_generation" in data
            and "era" in data
            and "session_instance" in data
            and "session_lane" in data
            and "session_provider" in data
            and "logical_request" in data
            and "logical_preparation" in data
            and "fee" in data
            and "disposition" in data
            and "reason" in data
            and "far_end_answered" in data
            and "caller_bytes_committed" in data
            and "final_target" in data
            and "dispatched" in data
            and "partitions" in data
        ):
            billing_type_0 = UnitBilling.from_dict(data)

            return billing_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for billing") from _last_err
    raise ValueError("Invalid value for billing")


def _parse_content_ref(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for content_ref")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class UnitRecord:
    """One unit, as its sealed audit record says (ADMIN-API-1.6 §3.4). Every field is derived from
    sealed bytes; nothing sealed before recipe `v7` is resolved from current configuration.

        Attributes:
            arrived_at_ms (int): The arrival, in milliseconds since the epoch.
            arrived_at_precision (str): `ms` for `v7` records; `s` before, whose arrival is the sealed second times 1000.
            attempts (list[UnitAttempt]): The first four attempts.
            attempts_total (int): Every attempt, including those beyond the four.
            attributes (UnitRecordAttributes): The facts the instance's plane declared its records carry (its `/kinds` row's
                `record_attributes`), each under the plane's name, from the record's sealed bytes: core
                names none of them. Empty for a kind that declares none.
            category (None | str): `plane` when the instance is known to this node, else null.
            delegate (None | UnitDelegate): The delegated (`bbd_`) token the unit was admitted on (sealed); null for every
                other
                credential and on a record sealed without it. The key is the root key it was minted under.
            delivery (None | UnitDelivery): How the answer reached its caller, as sealed with the unit's end; null on a
                record sealed
                without it.
            finish (str): `complete`, `turn_complete`, `partial` or `error`.
            group (None | str): Sealed (`v7`); null before.
            hash_ (str): The record's digest: joins `/audit/range`.
            instance (None | str): The instance, derived from the sealed destination.
            key (None | str): The `/keys` id of the caller; null for an arrival that never resolved.
            kind (None | str): The instance's kind id, derived at read; null when the instance no longer exists.
            labels (UnitRecordLabels): The allow-listed request labels (empty unless `records.labels` names some).
            minted_via (None | UnitMintedVia): Who minted the credential the unit was admitted on, when core's issuer did
                (sealed); null
                for every other credential and on a record sealed without it.
            op_class (str): The operation class.
            outcome (str): `completed`, `refused`, `failed`, `aborted` or `timed_out`.
            priced (bool): Whether `spend_micros` is served.
            priced_by (None | str): The entry that priced the answer, after amendments.
            provider (None | str): Sealed (`v7`); null before.
            rate_card_version (None | str): The sealed rate-card entry key (hex), or a legacy recipe's ordinal.
            reason (None | UnitReason): Why the unit did not complete; null when it did.
            schema (str): `busbar.unit_record.v1`.
            seq (str): The record's chain position, as decimal text.
            spend_micros (None | str): The unit's spend in micro-units (1e-6 of the cost unit), priced at read by the rule
                `/usage` uses, as exact decimal text (at most three fractional places): the exact sum of
                the unit's lines and fee, truncated once to whole nano-units. Null when unpriced (a class
                the rate card holds unpriced, or no rate card entry found).
            status (int | None): The answer's HTTP status; null when none was sealed.
            target (None | str): The sealed destination lane.
            timing (None | UnitTiming): The unit's timing (`v7`); null before.
            unit (None | str): The node-qualified unit id, `node_<16 hex>.<32 hex>.<unit key>`: the data plane's
                `X-Request-Id` and the join key to content. Null before `v7`, or with no boot nonce.
            unit_key (str): The unit key, per node and per boot: not a join id.
            usage (UnitUsage): What a unit used.
            user (None | str): The end user, when `records.user` is on (null until the plane projects one).
            billing (None | UnitBilling | Unset): Complete signed partition evidence, present only on v2 items.
            content_ref (None | str | Unset): `{deployment_id}/{YYYY-MM-DD}/{unit}`, when content export is configured.
    """

    arrived_at_ms: int

    arrived_at_precision: str

    attempts: list[UnitAttempt]

    attempts_total: int

    attributes: UnitRecordAttributes

    category: None | str

    delegate: None | UnitDelegate

    delivery: None | UnitDelivery

    finish: str

    group: None | str

    hash_: str

    instance: None | str

    key: None | str

    kind: None | str

    labels: UnitRecordLabels

    minted_via: None | UnitMintedVia

    op_class: str

    outcome: str

    priced: bool

    priced_by: None | str

    provider: None | str

    rate_card_version: None | str

    reason: None | UnitReason

    schema: str

    seq: str

    spend_micros: None | str

    status: int | None

    target: None | str

    timing: None | UnitTiming

    unit: None | str

    unit_key: str

    usage: UnitUsage

    user: None | str

    billing: None | UnitBilling | Unset = UNSET

    content_ref: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.arrived_at_ms, int) or isinstance(self.arrived_at_ms, bool):
            raise TypeError("Expected an integer for arrived_at_ms")
        if self.arrived_at_ms < 0:
            raise ValueError("arrived_at_ms must be >= 0")
        if self.arrived_at_ms > 18446744073709551615:
            raise ValueError("arrived_at_ms must be <= 18446744073709551615")
        if not isinstance(self.attempts_total, int) or isinstance(self.attempts_total, bool):
            raise TypeError("Expected an integer for attempts_total")
        if self.attempts_total < 0:
            raise ValueError("attempts_total must be >= 0")
        if self.attempts_total > 4294967295:
            raise ValueError("attempts_total must be <= 4294967295")
        if self.status is not None:
            if not isinstance(self.status, int) or isinstance(self.status, bool):
                raise TypeError("Expected an integer for status")
            if self.status < 0:
                raise ValueError("status must be >= 0")
            if self.status > 65535:
                raise ValueError("status must be <= 65535")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.arrived_at_ms, int) or isinstance(self.arrived_at_ms, bool):
            raise TypeError("Expected an integer for arrived_at_ms")
        if self.arrived_at_ms < 0:
            raise ValueError("arrived_at_ms must be >= 0")
        if self.arrived_at_ms > 18446744073709551615:
            raise ValueError("arrived_at_ms must be <= 18446744073709551615")
        arrived_at_ms = self.arrived_at_ms

        arrived_at_precision = self.arrived_at_precision

        attempts = [attempts_item_data.to_dict() for attempts_item_data in self.attempts]

        if not isinstance(self.attempts_total, int) or isinstance(self.attempts_total, bool):
            raise TypeError("Expected an integer for attempts_total")
        if self.attempts_total < 0:
            raise ValueError("attempts_total must be >= 0")
        if self.attempts_total > 4294967295:
            raise ValueError("attempts_total must be <= 4294967295")
        attempts_total = self.attempts_total

        attributes = self.attributes.to_dict()

        category: None | str
        category = self.category

        delegate: dict[str, Any] | None
        if isinstance(self.delegate, UnitDelegate):
            delegate = self.delegate.to_dict()
        else:
            delegate = self.delegate

        delivery: dict[str, Any] | None
        if isinstance(self.delivery, UnitDelivery):
            delivery = self.delivery.to_dict()
        else:
            delivery = self.delivery

        finish = self.finish

        group: None | str
        group = self.group

        hash_ = self.hash_

        instance: None | str
        instance = self.instance

        key: None | str
        key = self.key

        kind: None | str
        kind = self.kind

        labels = self.labels.to_dict()

        minted_via: dict[str, Any] | None
        if isinstance(self.minted_via, UnitMintedVia):
            minted_via = self.minted_via.to_dict()
        else:
            minted_via = self.minted_via

        op_class = self.op_class

        outcome = self.outcome

        priced = self.priced

        priced_by: None | str
        priced_by = self.priced_by

        provider: None | str
        provider = self.provider

        rate_card_version: None | str
        rate_card_version = self.rate_card_version

        reason: dict[str, Any] | None
        if isinstance(self.reason, UnitReason):
            reason = self.reason.to_dict()
        else:
            reason = self.reason

        schema = self.schema

        seq = self.seq

        spend_micros: None | str
        spend_micros = self.spend_micros

        if self.status is not None:
            if not isinstance(self.status, int) or isinstance(self.status, bool):
                raise TypeError("Expected an integer for status")
            if self.status < 0:
                raise ValueError("status must be >= 0")
            if self.status > 65535:
                raise ValueError("status must be <= 65535")
        status: int | None
        status = self.status

        target: None | str
        target = self.target

        timing: dict[str, Any] | None
        if isinstance(self.timing, UnitTiming):
            timing = self.timing.to_dict()
        else:
            timing = self.timing

        unit: None | str
        unit = self.unit

        unit_key = self.unit_key

        usage = self.usage.to_dict()

        user: None | str
        user = self.user

        billing: dict[str, Any] | None | Unset
        if isinstance(self.billing, Unset):
            billing = UNSET
        elif isinstance(self.billing, UnitBilling):
            billing = self.billing.to_dict()
        else:
            billing = self.billing

        content_ref: None | str | Unset
        if isinstance(self.content_ref, Unset):
            content_ref = UNSET
        else:
            content_ref = self.content_ref

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["arrived_at_ms"] = arrived_at_ms
        field_dict["arrived_at_precision"] = arrived_at_precision
        field_dict["attempts"] = attempts
        field_dict["attempts_total"] = attempts_total
        field_dict["attributes"] = attributes
        field_dict["category"] = category
        field_dict["delegate"] = delegate
        field_dict["delivery"] = delivery
        field_dict["finish"] = finish
        field_dict["group"] = group
        field_dict["hash"] = hash_
        field_dict["instance"] = instance
        field_dict["key"] = key
        field_dict["kind"] = kind
        field_dict["labels"] = labels
        field_dict["minted_via"] = minted_via
        field_dict["op_class"] = op_class
        field_dict["outcome"] = outcome
        field_dict["priced"] = priced
        field_dict["priced_by"] = priced_by
        field_dict["provider"] = provider
        field_dict["rate_card_version"] = rate_card_version
        field_dict["reason"] = reason
        field_dict["schema"] = schema
        field_dict["seq"] = seq
        field_dict["spend_micros"] = spend_micros
        field_dict["status"] = status
        field_dict["target"] = target
        field_dict["timing"] = timing
        field_dict["unit"] = unit
        field_dict["unit_key"] = unit_key
        field_dict["usage"] = usage
        field_dict["user"] = user
        if not isinstance(billing, Unset):
            field_dict["billing"] = billing
        if not isinstance(content_ref, Unset):
            field_dict["content_ref"] = content_ref

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitRecord.from_dict requires a mapping")
        d = dict(src_dict)
        arrived_at_ms = d.pop("arrived_at_ms")
        if not isinstance(arrived_at_ms, int) or isinstance(arrived_at_ms, bool):
            raise TypeError("Expected an integer for arrived_at_ms")
        if arrived_at_ms < 0:
            raise ValueError("arrived_at_ms must be >= 0")
        if arrived_at_ms > 18446744073709551615:
            raise ValueError("arrived_at_ms must be <= 18446744073709551615")

        arrived_at_precision = d.pop("arrived_at_precision")
        if not isinstance(arrived_at_precision, str):
            raise TypeError("Expected a string for arrived_at_precision")

        _attempts = d.pop("attempts")
        if not isinstance(_attempts, list):
            raise TypeError("Expected a list for attempts")
        attempts = [UnitAttempt.from_dict(attempts_item_data) for attempts_item_data in _attempts]

        attempts_total = d.pop("attempts_total")
        if not isinstance(attempts_total, int) or isinstance(attempts_total, bool):
            raise TypeError("Expected an integer for attempts_total")
        if attempts_total < 0:
            raise ValueError("attempts_total must be >= 0")
        if attempts_total > 4294967295:
            raise ValueError("attempts_total must be <= 4294967295")

        attributes = UnitRecordAttributes.from_dict(d.pop("attributes"))

        category = _parse_category(d.pop("category"))

        delegate = _parse_delegate(d.pop("delegate"))

        delivery = _parse_delivery(d.pop("delivery"))

        finish = d.pop("finish")
        if not isinstance(finish, str):
            raise TypeError("Expected a string for finish")

        group = _parse_group(d.pop("group"))

        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")

        instance = _parse_instance(d.pop("instance"))

        key = _parse_key(d.pop("key"))

        kind = _parse_kind(d.pop("kind"))

        labels = UnitRecordLabels.from_dict(d.pop("labels"))

        minted_via = _parse_minted_via(d.pop("minted_via"))

        op_class = d.pop("op_class")
        if not isinstance(op_class, str):
            raise TypeError("Expected a string for op_class")

        outcome = d.pop("outcome")
        if not isinstance(outcome, str):
            raise TypeError("Expected a string for outcome")

        priced = d.pop("priced")
        if not isinstance(priced, bool):
            raise TypeError("Expected a boolean for priced")

        priced_by = _parse_priced_by(d.pop("priced_by"))

        provider = _parse_provider(d.pop("provider"))

        rate_card_version = _parse_rate_card_version(d.pop("rate_card_version"))

        reason = _parse_reason(d.pop("reason"))

        schema = d.pop("schema")
        if not isinstance(schema, str):
            raise TypeError("Expected a string for schema")

        seq = d.pop("seq")
        if not isinstance(seq, str):
            raise TypeError("Expected a string for seq")

        spend_micros = _parse_spend_micros(d.pop("spend_micros"))

        status = _parse_status(d.pop("status"))

        if status is not None:
            if not isinstance(status, int) or isinstance(status, bool):
                raise TypeError("Expected an integer for status")
            if status < 0:
                raise ValueError("status must be >= 0")
            if status > 65535:
                raise ValueError("status must be <= 65535")

        target = _parse_target(d.pop("target"))

        timing = _parse_timing(d.pop("timing"))

        unit = _parse_unit(d.pop("unit"))

        unit_key = d.pop("unit_key")
        if not isinstance(unit_key, str):
            raise TypeError("Expected a string for unit_key")

        usage = UnitUsage.from_dict(d.pop("usage"))

        user = _parse_user(d.pop("user"))

        billing = _parse_billing(d.pop("billing", UNSET))

        content_ref = _parse_content_ref(d.pop("content_ref", UNSET))

        if cls is UnitRecord:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_record = cls(
                arrived_at_ms,
                arrived_at_precision,
                attempts,
                attempts_total,
                attributes,
                category,
                delegate,
                delivery,
                finish,
                group,
                hash_,
                instance,
                key,
                kind,
                labels,
                minted_via,
                op_class,
                outcome,
                priced,
                priced_by,
                provider,
                rate_card_version,
                reason,
                schema,
                seq,
                spend_micros,
                status,
                target,
                timing,
                unit,
                unit_key,
                usage,
                user,
                billing,
                content_ref,
            )
        else:
            unit_record = cls(
                arrived_at_ms=arrived_at_ms,
                arrived_at_precision=arrived_at_precision,
                attempts=attempts,
                attempts_total=attempts_total,
                attributes=attributes,
                category=category,
                delegate=delegate,
                delivery=delivery,
                finish=finish,
                group=group,
                hash_=hash_,
                instance=instance,
                key=key,
                kind=kind,
                labels=labels,
                minted_via=minted_via,
                op_class=op_class,
                outcome=outcome,
                priced=priced,
                priced_by=priced_by,
                provider=provider,
                rate_card_version=rate_card_version,
                reason=reason,
                schema=schema,
                seq=seq,
                spend_micros=spend_micros,
                status=status,
                target=target,
                timing=timing,
                unit=unit,
                unit_key=unit_key,
                usage=usage,
                user=user,
                billing=billing,
                content_ref=content_ref,
            )

        if d or cls is not UnitRecord:
            unit_record.additional_properties = d
        return unit_record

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
from ..models.unit_attempt import UnitAttempt
from ..models.unit_billing import UnitBilling
from ..models.unit_delegate import UnitDelegate
from ..models.unit_delivery import UnitDelivery
from ..models.unit_minted_via import UnitMintedVia
from ..models.unit_reason import UnitReason
from ..models.unit_record_attributes import UnitRecordAttributes
from ..models.unit_record_labels import UnitRecordLabels
from ..models.unit_timing import UnitTiming
from ..models.unit_usage import UnitUsage
