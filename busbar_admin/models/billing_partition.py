from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.billing_partition_classes import BillingPartitionClasses


T = TypeVar("T", bound="BillingPartition")


def _parse_dispatch(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for dispatch")
    return cast("int | None", data)


def _parse_preparation(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for preparation")
    return cast("int | None", data)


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


def _parse_resource(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for resource")
    return cast("None | str", data)


def _parse_selected_set(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for selected_set")
    return cast("None | str", data)


def _parse_transport(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for transport")
    return cast("None | str", data)


@_attrs_define(repr=False)
class BillingPartition:
    """One retained session or preparation; diagnostic attempts never truncate this list.

    Attributes:
        classes (BillingPartitionClasses): All declared classes, including unknown and zero.
        dispatch (int | None): Actual committed dispatch ordinal, if any.
        finality (str): `complete`, `partial` or `unknown` source coverage.
        instance (str): Original configured instance.
        kind (str): The captured target kind: the host session, the selected lane target, or a registration.
        lane (str): Qualified logical lane.
        preparation (int | None): Nonzero preparation ordinal for an attempt.
        priced_by (None | str): Historical entry used for this component, null if unpriced.
        provider (None | str): Actual configured provider.
        resource (None | str): Canonical resource identity.
        scope (str): `session` or `attempt`.
        selected_set (None | str): Actual selected member set of the plane's declared root term (wire name pinned by the
            stored record contract).
        transport (None | str): `prepared`, `committed`, `no_send`, or null for session.
    """

    classes: BillingPartitionClasses

    dispatch: int | None

    finality: str

    instance: str

    kind: str

    lane: str

    preparation: int | None

    priced_by: None | str

    provider: None | str

    resource: None | str

    scope: str

    selected_set: None | str

    transport: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.dispatch is not None:
            if not isinstance(self.dispatch, int) or isinstance(self.dispatch, bool):
                raise TypeError("Expected an integer for dispatch")
            if self.dispatch < 0:
                raise ValueError("dispatch must be >= 0")
            if self.dispatch > 4294967295:
                raise ValueError("dispatch must be <= 4294967295")
        if self.preparation is not None:
            if not isinstance(self.preparation, int) or isinstance(self.preparation, bool):
                raise TypeError("Expected an integer for preparation")
            if self.preparation < 0:
                raise ValueError("preparation must be >= 0")
            if self.preparation > 4294967295:
                raise ValueError("preparation must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        classes = self.classes.to_dict()

        if self.dispatch is not None:
            if not isinstance(self.dispatch, int) or isinstance(self.dispatch, bool):
                raise TypeError("Expected an integer for dispatch")
            if self.dispatch < 0:
                raise ValueError("dispatch must be >= 0")
            if self.dispatch > 4294967295:
                raise ValueError("dispatch must be <= 4294967295")
        dispatch: int | None
        dispatch = self.dispatch

        finality = self.finality

        instance = self.instance

        kind = self.kind

        lane = self.lane

        if self.preparation is not None:
            if not isinstance(self.preparation, int) or isinstance(self.preparation, bool):
                raise TypeError("Expected an integer for preparation")
            if self.preparation < 0:
                raise ValueError("preparation must be >= 0")
            if self.preparation > 4294967295:
                raise ValueError("preparation must be <= 4294967295")
        preparation: int | None
        preparation = self.preparation

        priced_by: None | str
        priced_by = self.priced_by

        provider: None | str
        provider = self.provider

        resource: None | str
        resource = self.resource

        scope = self.scope

        selected_set: None | str
        selected_set = self.selected_set

        transport: None | str
        transport = self.transport

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["classes"] = classes
        field_dict["dispatch"] = dispatch
        field_dict["finality"] = finality
        field_dict["instance"] = instance
        field_dict["kind"] = kind
        field_dict["lane"] = lane
        field_dict["preparation"] = preparation
        field_dict["priced_by"] = priced_by
        field_dict["provider"] = provider
        field_dict["resource"] = resource
        field_dict["scope"] = scope
        field_dict["selected_set"] = selected_set
        field_dict["transport"] = transport

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BillingPartition.from_dict requires a mapping")
        d = dict(src_dict)
        classes = BillingPartitionClasses.from_dict(d.pop("classes"))

        dispatch = _parse_dispatch(d.pop("dispatch"))

        if dispatch is not None:
            if not isinstance(dispatch, int) or isinstance(dispatch, bool):
                raise TypeError("Expected an integer for dispatch")
            if dispatch < 0:
                raise ValueError("dispatch must be >= 0")
            if dispatch > 4294967295:
                raise ValueError("dispatch must be <= 4294967295")

        finality = d.pop("finality")
        if not isinstance(finality, str):
            raise TypeError("Expected a string for finality")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        lane = d.pop("lane")
        if not isinstance(lane, str):
            raise TypeError("Expected a string for lane")

        preparation = _parse_preparation(d.pop("preparation"))

        if preparation is not None:
            if not isinstance(preparation, int) or isinstance(preparation, bool):
                raise TypeError("Expected an integer for preparation")
            if preparation < 0:
                raise ValueError("preparation must be >= 0")
            if preparation > 4294967295:
                raise ValueError("preparation must be <= 4294967295")

        priced_by = _parse_priced_by(d.pop("priced_by"))

        provider = _parse_provider(d.pop("provider"))

        resource = _parse_resource(d.pop("resource"))

        scope = d.pop("scope")
        if not isinstance(scope, str):
            raise TypeError("Expected a string for scope")

        selected_set = _parse_selected_set(d.pop("selected_set"))

        transport = _parse_transport(d.pop("transport"))

        if cls is BillingPartition:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            billing_partition = cls(
                classes,
                dispatch,
                finality,
                instance,
                kind,
                lane,
                preparation,
                priced_by,
                provider,
                resource,
                scope,
                selected_set,
                transport,
            )
        else:
            billing_partition = cls(
                classes=classes,
                dispatch=dispatch,
                finality=finality,
                instance=instance,
                kind=kind,
                lane=lane,
                preparation=preparation,
                priced_by=priced_by,
                provider=provider,
                resource=resource,
                scope=scope,
                selected_set=selected_set,
                transport=transport,
            )

        if d or cls is not BillingPartition:
            billing_partition.additional_properties = d
        return billing_partition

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
from ..models.billing_partition_classes import BillingPartitionClasses
