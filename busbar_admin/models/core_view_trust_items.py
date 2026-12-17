from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.core_view_trust_items_state import CoreViewTrustItemsState
from ..types import to_standard_json

T = TypeVar("T", bound="CoreViewTrustItems")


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


def _parse_seen(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for seen")
    return cast("None | str", data)


@_attrs_define(repr=False)
class CoreViewTrustItems:
    """One `items` row.

    Attributes:
        approved (None | str): What it is approved at.
        counterparty (str):
        demoted (bool):
        instance (str):
        item (None | str): `null` on a counterparty row.
        key (str): `<instance>/<counterparty>[/<item>]`: what `POST /trust/approve` and `/revoke` name.
        seen (None | str): What it was last sighted at: the digest an operator reviews before deciding.
        state (CoreViewTrustItemsState):
    """

    approved: None | str

    counterparty: str

    demoted: bool

    instance: str

    item: None | str

    key: str

    seen: None | str

    state: CoreViewTrustItemsState

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approved: None | str
        approved = self.approved

        counterparty = self.counterparty

        demoted = self.demoted

        instance = self.instance

        item: None | str
        item = self.item

        key = self.key

        seen: None | str
        seen = self.seen

        state = self.state.value

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["approved"] = approved
        field_dict["counterparty"] = counterparty
        field_dict["demoted"] = demoted
        field_dict["instance"] = instance
        field_dict["item"] = item
        field_dict["key"] = key
        field_dict["seen"] = seen
        field_dict["state"] = state

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreViewTrustItems.from_dict requires a mapping")
        d = dict(src_dict)

        approved = _parse_approved(d.pop("approved"))

        counterparty = d.pop("counterparty")
        if not isinstance(counterparty, str):
            raise TypeError("Expected a string for counterparty")

        demoted = d.pop("demoted")
        if not isinstance(demoted, bool):
            raise TypeError("Expected a boolean for demoted")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        item = _parse_item(d.pop("item"))

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        seen = _parse_seen(d.pop("seen"))

        state = CoreViewTrustItemsState(d.pop("state"))

        if cls is CoreViewTrustItems:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            core_view_trust_items = cls(
                approved,
                counterparty,
                demoted,
                instance,
                item,
                key,
                seen,
                state,
            )
        else:
            core_view_trust_items = cls(
                approved=approved,
                counterparty=counterparty,
                demoted=demoted,
                instance=instance,
                item=item,
                key=key,
                seen=seen,
                state=state,
            )

        if d or cls is not CoreViewTrustItems:
            core_view_trust_items.additional_properties = d
        return core_view_trust_items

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
