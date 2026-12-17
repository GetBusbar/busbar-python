from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="InfoCrypto")


def _parse_validation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for validation")
    return cast("None | str", data)


@_attrs_define(repr=False)
class InfoCrypto:
    """`InfoView.crypto` (ADMIN-API-1.6 §10.1, E-17): the one validated-mode answer, the same
    values `core/process` `state.crypto` serves.

        Attributes:
            validated_mode (bool): True only when the linked crypto backend states a validation; derived from that statement
                alone, never from the backend's name, a feature, an entitlement or configuration.
            validation (None | str): The linked backend's validation statement (a certificate reference), or null.
    """

    validated_mode: bool

    validation: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        validated_mode = self.validated_mode

        validation: None | str
        validation = self.validation

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["validated_mode"] = validated_mode
        field_dict["validation"] = validation

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InfoCrypto.from_dict requires a mapping")
        d = dict(src_dict)
        validated_mode = d.pop("validated_mode")
        if not isinstance(validated_mode, bool):
            raise TypeError("Expected a boolean for validated_mode")

        validation = _parse_validation(d.pop("validation"))

        if cls is InfoCrypto:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            info_crypto = cls(
                validated_mode,
                validation,
            )
        else:
            info_crypto = cls(
                validated_mode=validated_mode,
                validation=validation,
            )

        if d or cls is not InfoCrypto:
            info_crypto.additional_properties = d
        return info_crypto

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
