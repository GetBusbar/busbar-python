from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TrustKeyView")


def _parse_item(data: object) -> None | str:
    if data is None:
        return data
    return cast("None | str", data)


def _parse_approved(data: object) -> None | str:
    if data is None:
        return data
    return cast("None | str", data)


def _parse_seen(data: object) -> None | str:
    if data is None:
        return data
    return cast("None | str", data)


@_attrs_define(repr=False)
class TrustKeyView:
    """One trust key of the kernel's trust book and its state.

    Attributes:
        key (str): The key, `<instance>/<counterparty>[/<item>]`: what `POST /trust/approve` and `/revoke` name.
        instance (str): The plane instance label.
        counterparty (str): The counterparty, as the instance's configuration names it.
        item (None | str): The item at the counterparty, for an item key.
        state (str): `new` (sighted and never approved, or revoked: refused), `approved` (approved, not sighted
            since), `same` (sighted as approved), `drifted` (sighted other than approved: refused until
            re-approved) or `quarantined` (the counterparty's catalogue moved: refused until re-approved).
        approved (None | str): What it is approved at: the catalogue hash, or the item's digest.
        seen (None | str): What it was last sighted at.
    """

    key: str
    instance: str
    counterparty: str
    item: None | str
    state: str
    approved: None | str
    seen: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        instance = self.instance

        counterparty = self.counterparty

        item: None | str
        item = self.item

        state = self.state

        approved: None | str
        approved = self.approved

        seen: None | str
        seen = self.seen

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "instance": instance,
                "counterparty": counterparty,
                "item": item,
                "state": state,
                "approved": approved,
                "seen": seen,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        instance = d.pop("instance")

        counterparty = d.pop("counterparty")

        item = _parse_item(d.pop("item"))

        state = d.pop("state")

        approved = _parse_approved(d.pop("approved"))

        seen = _parse_seen(d.pop("seen"))

        if cls is TrustKeyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            trust_key_view = cls(
                key,
                instance,
                counterparty,
                item,
                state,
                approved,
                seen,
            )
        else:
            trust_key_view = cls(
                key=key,
                instance=instance,
                counterparty=counterparty,
                item=item,
                state=state,
                approved=approved,
                seen=seen,
            )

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
