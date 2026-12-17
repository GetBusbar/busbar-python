from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CoreStateProcessCrypto")


def _parse_validation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for validation")
    return cast("None | str", data)


@_attrs_define(repr=False)
class CoreStateProcessCrypto:
    """The linked crypto backend.

    Attributes:
        api (int): The crypto backend contract version (3 in 1.6.0).
        backend (str): The linked crypto backend's name (`software` in core; a private build's backend states its own).
        module (str): The linked crypto module's version.
        validated_mode (bool): True only when the linked backend states a validation; the same value as /info
            crypto.validated_mode.
        validation (None | str): The linked backend's validation statement (a certificate reference), or null; the same
            value as /info crypto.validation.
    """

    api: int

    backend: str

    module: str

    validated_mode: bool

    validation: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api = self.api

        backend = self.backend

        module = self.module

        validated_mode = self.validated_mode

        validation: None | str
        validation = self.validation

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["api"] = api
        field_dict["backend"] = backend
        field_dict["module"] = module
        field_dict["validated_mode"] = validated_mode
        field_dict["validation"] = validation

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreStateProcessCrypto.from_dict requires a mapping")
        d = dict(src_dict)
        api = d.pop("api")
        if not isinstance(api, int) or isinstance(api, bool):
            raise TypeError("Expected an integer for api")

        backend = d.pop("backend")
        if not isinstance(backend, str):
            raise TypeError("Expected a string for backend")

        module = d.pop("module")
        if not isinstance(module, str):
            raise TypeError("Expected a string for module")

        validated_mode = d.pop("validated_mode")
        if not isinstance(validated_mode, bool):
            raise TypeError("Expected a boolean for validated_mode")

        validation = _parse_validation(d.pop("validation"))

        if cls is CoreStateProcessCrypto:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            core_state_process_crypto = cls(
                api,
                backend,
                module,
                validated_mode,
                validation,
            )
        else:
            core_state_process_crypto = cls(
                api=api,
                backend=backend,
                module=module,
                validated_mode=validated_mode,
                validation=validation,
            )

        if d or cls is not CoreStateProcessCrypto:
            core_state_process_crypto.additional_properties = d
        return core_state_process_crypto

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
