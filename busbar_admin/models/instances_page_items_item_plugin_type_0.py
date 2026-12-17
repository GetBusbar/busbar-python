from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="InstancesPageItemsItemPluginType0")


def _parse_key_fingerprint(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for key_fingerprint")
    return cast("None | str | Unset", data)


def _parse_publisher(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for publisher")
    return cast("None | str | Unset", data)


def _parse_version(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for version")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class InstancesPageItemsItemPluginType0:
    """
    Attributes:
        key_fingerprint (None | str | Unset):
        name (str | Unset):
        publisher (None | str | Unset):
        version (None | str | Unset):
    """

    key_fingerprint: None | str | Unset = UNSET

    name: str | Unset = UNSET

    publisher: None | str | Unset = UNSET

    version: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_fingerprint: None | str | Unset
        if isinstance(self.key_fingerprint, Unset):
            key_fingerprint = UNSET
        else:
            key_fingerprint = self.key_fingerprint

        name = self.name

        publisher: None | str | Unset
        if isinstance(self.publisher, Unset):
            publisher = UNSET
        else:
            publisher = self.publisher

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        if not isinstance(key_fingerprint, Unset):
            field_dict["key_fingerprint"] = key_fingerprint
        if not isinstance(name, Unset):
            field_dict["name"] = name
        if not isinstance(publisher, Unset):
            field_dict["publisher"] = publisher
        if not isinstance(version, Unset):
            field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InstancesPageItemsItemPluginType0.from_dict requires a mapping")
        d = dict(src_dict)

        key_fingerprint = _parse_key_fingerprint(d.pop("key_fingerprint", UNSET))

        name = d.pop("name", UNSET)
        if not isinstance(name, Unset) and (not isinstance(name, str)):
            raise TypeError("Expected a string for name")

        publisher = _parse_publisher(d.pop("publisher", UNSET))

        version = _parse_version(d.pop("version", UNSET))

        if cls is InstancesPageItemsItemPluginType0:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            instances_page_items_item_plugin_type_0 = cls(
                key_fingerprint,
                name,
                publisher,
                version,
            )
        else:
            instances_page_items_item_plugin_type_0 = cls(
                key_fingerprint=key_fingerprint,
                name=name,
                publisher=publisher,
                version=version,
            )

        if d or cls is not InstancesPageItemsItemPluginType0:
            instances_page_items_item_plugin_type_0.additional_properties = d
        return instances_page_items_item_plugin_type_0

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
