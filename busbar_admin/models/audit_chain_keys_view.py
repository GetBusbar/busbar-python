from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.audit_chain_key_view import AuditChainKeyView


T = TypeVar("T", bound="AuditChainKeysView")


def _parse_next_cursor(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for next_cursor")
    return cast("None | str", data)


@_attrs_define(repr=False)
class AuditChainKeysView:
    """`GET /audit/keys`: the public keys the chain is signed with.

    Attributes:
        algorithm (str):
        items (list[AuditChainKeyView]): This page of public keys, in key-id order; empty when the node signs none.
        next_cursor (None | str): The shared cursor for the next page, or null after the final key.
        recipe (str):
        signature_domain (str):
    """

    algorithm: str

    items: list[AuditChainKeyView]

    next_cursor: None | str

    recipe: str

    signature_domain: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        items = [items_item_data.to_dict() for items_item_data in self.items]

        next_cursor: None | str
        next_cursor = self.next_cursor

        recipe = self.recipe

        signature_domain = self.signature_domain

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["algorithm"] = algorithm
        field_dict["items"] = items
        field_dict["next_cursor"] = next_cursor
        field_dict["recipe"] = recipe
        field_dict["signature_domain"] = signature_domain

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainKeysView.from_dict requires a mapping")
        d = dict(src_dict)
        algorithm = d.pop("algorithm")
        if not isinstance(algorithm, str):
            raise TypeError("Expected a string for algorithm")

        _items = d.pop("items")
        if not isinstance(_items, list):
            raise TypeError("Expected a list for items")
        items = [AuditChainKeyView.from_dict(items_item_data) for items_item_data in _items]

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        recipe = d.pop("recipe")
        if not isinstance(recipe, str):
            raise TypeError("Expected a string for recipe")

        signature_domain = d.pop("signature_domain")
        if not isinstance(signature_domain, str):
            raise TypeError("Expected a string for signature_domain")

        if cls is AuditChainKeysView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_keys_view = cls(
                algorithm,
                items,
                next_cursor,
                recipe,
                signature_domain,
            )
        else:
            audit_chain_keys_view = cls(
                algorithm=algorithm,
                items=items,
                next_cursor=next_cursor,
                recipe=recipe,
                signature_domain=signature_domain,
            )

        if d or cls is not AuditChainKeysView:
            audit_chain_keys_view.additional_properties = d
        return audit_chain_keys_view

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
from ..models.audit_chain_key_view import AuditChainKeyView
