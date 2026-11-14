from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.audit_chain_key_view import AuditChainKeyView


T = TypeVar("T", bound="AuditChainKeysView")


@_attrs_define(repr=False)
class AuditChainKeysView:
    """`GET /audit/keys`: the public keys the chain is signed with.

    Attributes:
        recipe (str):
        signature_domain (str):
        algorithm (str):
        keys (list[AuditChainKeyView]): Every public key this node signs records under; empty when it signs none.
    """

    recipe: str
    signature_domain: str
    algorithm: str
    keys: list[AuditChainKeyView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipe = self.recipe

        signature_domain = self.signature_domain

        algorithm = self.algorithm

        keys = []
        for keys_item_data in self.keys:
            keys_item = keys_item_data.to_dict()
            keys.append(keys_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "recipe": recipe,
                "signature_domain": signature_domain,
                "algorithm": algorithm,
                "keys": keys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipe = d.pop("recipe")

        signature_domain = d.pop("signature_domain")

        algorithm = d.pop("algorithm")

        keys = []
        _keys = d.pop("keys")
        for keys_item_data in _keys:
            keys_item = AuditChainKeyView.from_dict(keys_item_data)

            keys.append(keys_item)

        if cls is AuditChainKeysView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_keys_view = cls(
                recipe,
                signature_domain,
                algorithm,
                keys,
            )
        else:
            audit_chain_keys_view = cls(
                recipe=recipe,
                signature_domain=signature_domain,
                algorithm=algorithm,
                keys=keys,
            )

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
