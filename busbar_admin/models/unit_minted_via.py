from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitMintedVia")


@_attrs_define(repr=False)
class UnitMintedVia:
    """Who minted the credential a unit was admitted on.

    Attributes:
        client (str): The client the credential was issued to, as the issuer names it.
        issuer (str): The issuing provider, as the credential record names it (core's own issuer included).
    """

    client: str

    issuer: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client = self.client

        issuer = self.issuer

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["client"] = client
        field_dict["issuer"] = issuer

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitMintedVia.from_dict requires a mapping")
        d = dict(src_dict)
        client = d.pop("client")
        if not isinstance(client, str):
            raise TypeError("Expected a string for client")

        issuer = d.pop("issuer")
        if not isinstance(issuer, str):
            raise TypeError("Expected a string for issuer")

        if cls is UnitMintedVia:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_minted_via = cls(
                client,
                issuer,
            )
        else:
            unit_minted_via = cls(
                client=client,
                issuer=issuer,
            )

        if d or cls is not UnitMintedVia:
            unit_minted_via.additional_properties = d
        return unit_minted_via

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
