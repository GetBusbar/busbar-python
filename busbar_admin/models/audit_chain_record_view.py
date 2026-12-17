from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.audit_recipe_element_type_1 import AuditRecipeElementType1


T = TypeVar("T", bound="AuditChainRecordView")


def _parse_key_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for key_id")
    return cast("None | str", data)


def _parse_signature(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for signature")
    return cast("None | str", data)


def _parse_componentsschemas_audit_recipe_value_type_1_item(
    data: object,
) -> AuditRecipeElementType1 | str:
    try:
        if isinstance(data, dict):
            componentsschemas_audit_recipe_element_type_1 = AuditRecipeElementType1.from_dict(data)

            return componentsschemas_audit_recipe_element_type_1
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for componentsschemas_audit_recipe_value_type_1_item")
    return cast("AuditRecipeElementType1 | str", data)


def _parse_additional_property(data: object) -> list[AuditRecipeElementType1 | str] | str:
    try:
        if isinstance(data, list):
            _componentsschemas_audit_recipe_value_type_1 = data
            if not isinstance(_componentsschemas_audit_recipe_value_type_1, list):
                raise TypeError("Expected a list for /components/schemas/AuditRecipeValue_type_1")
            componentsschemas_audit_recipe_value_type_1 = []
            for componentsschemas_audit_recipe_value_type_1_item_data in _componentsschemas_audit_recipe_value_type_1:
                componentsschemas_audit_recipe_value_type_1_item = (
                    _parse_componentsschemas_audit_recipe_value_type_1_item(
                        componentsschemas_audit_recipe_value_type_1_item_data
                    )
                )

                componentsschemas_audit_recipe_value_type_1.append(componentsschemas_audit_recipe_value_type_1_item)

            return componentsschemas_audit_recipe_value_type_1
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for additional_property")
    return cast("list[AuditRecipeElementType1 | str] | str", data)


@_attrs_define(repr=False)
class AuditChainRecordView:
    """One sealed record: the digest recipe's fields, in the recipe's order (every value a string: a
    text as its text, a number as its decimal text; each repeated group as an array under its own
    name), then the record's digest and signature.

        Attributes:
            hash_ (str):
            key_id (None | str):
            signature (None | str):
    """

    hash_: str

    key_id: None | str

    signature: None | str

    additional_properties: dict[str, list[AuditRecipeElementType1 | str] | str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        key_id: None | str
        key_id = self.key_id

        signature: None | str
        signature = self.signature

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, list):
                field_dict[prop_name] = []
                for componentsschemas_audit_recipe_value_type_1_item_data in prop:
                    componentsschemas_audit_recipe_value_type_1_item: dict[str, Any] | str
                    if isinstance(componentsschemas_audit_recipe_value_type_1_item_data, AuditRecipeElementType1):
                        componentsschemas_audit_recipe_value_type_1_item = (
                            componentsschemas_audit_recipe_value_type_1_item_data.to_dict()
                        )
                    else:
                        componentsschemas_audit_recipe_value_type_1_item = (
                            componentsschemas_audit_recipe_value_type_1_item_data
                        )
                    field_dict[prop_name].append(componentsschemas_audit_recipe_value_type_1_item)

            else:
                field_dict[prop_name] = prop
        field_dict["hash"] = hash_
        field_dict["key_id"] = key_id
        field_dict["signature"] = signature

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainRecordView.from_dict requires a mapping")
        d = dict(src_dict)
        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")

        key_id = _parse_key_id(d.pop("key_id"))

        signature = _parse_signature(d.pop("signature"))

        if cls is AuditChainRecordView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_record_view = cls(
                hash_,
                key_id,
                signature,
            )
        else:
            audit_chain_record_view = cls(
                hash_=hash_,
                key_id=key_id,
                signature=signature,
            )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        audit_chain_record_view.additional_properties = additional_properties
        return audit_chain_record_view

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> list[AuditRecipeElementType1 | str] | str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: list[AuditRecipeElementType1 | str] | str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.audit_recipe_element_type_1 import AuditRecipeElementType1
