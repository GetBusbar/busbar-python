from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="TrustKeyView")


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
class TrustKeyView:
    """One trust key of the kernel's trust book and its state.

    Attributes:
        approved (None | str): What it is approved at: the catalogue hash, or the item's digest.
        counterparty (str): The counterparty, as the instance's configuration names it.
        instance (str): The plane instance label.
        item (None | str): The item at the counterparty, for an item key.
        key (str): The key, `<instance>/<counterparty>[/<item>]`: what `POST /trust/approve` and `/revoke` name.
        seen (None | str): What it was last sighted at.
        state (str): `new` (sighted and never approved, or revoked: refused), `approved` (approved, not sighted
            since), `same` (sighted as approved), `drifted` (sighted other than approved: refused until
            re-approved) or `quarantined` (the counterparty's catalogue moved: refused until re-approved).
    """

    approved: None | str

    counterparty: str

    instance: str

    item: None | str

    key: str

    seen: None | str

    state: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approved: None | str
        approved = self.approved

        counterparty = self.counterparty

        instance = self.instance

        item: None | str
        item = self.item

        key = self.key

        seen: None | str
        seen = self.seen

        state = self.state

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["approved"] = approved
        field_dict["counterparty"] = counterparty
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
            raise TypeError("TrustKeyView.from_dict requires a mapping")
        d = dict(src_dict)

        approved = _parse_approved(d.pop("approved"))

        counterparty = d.pop("counterparty")
        if not isinstance(counterparty, str):
            raise TypeError("Expected a string for counterparty")

        instance = d.pop("instance")
        if not isinstance(instance, str):
            raise TypeError("Expected a string for instance")

        item = _parse_item(d.pop("item"))

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        seen = _parse_seen(d.pop("seen"))

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        if cls is TrustKeyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            trust_key_view = cls(
                approved,
                counterparty,
                instance,
                item,
                key,
                seen,
                state,
            )
        else:
            trust_key_view = cls(
                approved=approved,
                counterparty=counterparty,
                instance=instance,
                item=item,
                key=key,
                seen=seen,
                state=state,
            )

        if d or cls is not TrustKeyView:
            trust_key_view.additional_properties = d
        return trust_key_view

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
