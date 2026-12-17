from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="RecordsSource")


def _parse_deployment_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for deployment_id")
    return cast("None | str", data)


def _parse_process_boot_nonce(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for process_boot_nonce")
    return cast("None | str", data)


@_attrs_define(repr=False)
class RecordsSource:
    """Who answered a `/records` read. Records are per node: the `core/process` view `nodes` lists every node.

    Attributes:
        deployment_id (None | str): `dep_` + 32 hex; null before the node has published its identity.
        node_id (str): `node_` + 16 hex: the node whose chain this is.
        process_boot_nonce (None | str): The 32-hex boot nonce of the answering process; null when it has none.
    """

    deployment_id: None | str

    node_id: str

    process_boot_nonce: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployment_id: None | str
        deployment_id = self.deployment_id

        node_id = self.node_id

        process_boot_nonce: None | str
        process_boot_nonce = self.process_boot_nonce

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["deployment_id"] = deployment_id
        field_dict["node_id"] = node_id
        field_dict["process_boot_nonce"] = process_boot_nonce

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RecordsSource.from_dict requires a mapping")
        d = dict(src_dict)

        deployment_id = _parse_deployment_id(d.pop("deployment_id"))

        node_id = d.pop("node_id")
        if not isinstance(node_id, str):
            raise TypeError("Expected a string for node_id")

        process_boot_nonce = _parse_process_boot_nonce(d.pop("process_boot_nonce"))

        if cls is RecordsSource:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            records_source = cls(
                deployment_id,
                node_id,
                process_boot_nonce,
            )
        else:
            records_source = cls(
                deployment_id=deployment_id,
                node_id=node_id,
                process_boot_nonce=process_boot_nonce,
            )

        if d or cls is not RecordsSource:
            records_source.additional_properties = d
        return records_source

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
