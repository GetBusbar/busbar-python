from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="PluginTrustView")


def _parse_key_fingerprint(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for key_fingerprint")
    return cast("None | str", data)


def _parse_keys_doc_version(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for keys_doc_version")
    return cast("int | None", data)


@_attrs_define(repr=False)
class PluginTrustView:
    """Signed admin image trust evidence (ADMIN-API-1.6.r5 §16.3). Signature presence
    is informational; only a satisfying verifier result supplies a fingerprint.

        Attributes:
            key_fingerprint (None | str):
            keys_doc_version (int | None):
            signature_present (bool):
            verdict (str):
    """

    key_fingerprint: None | str

    keys_doc_version: int | None

    signature_present: bool

    verdict: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.keys_doc_version is not None:
            if not isinstance(self.keys_doc_version, int) or isinstance(self.keys_doc_version, bool):
                raise TypeError("Expected an integer for keys_doc_version")
            if self.keys_doc_version < 0:
                raise ValueError("keys_doc_version must be >= 0")
            if self.keys_doc_version > 18446744073709551615:
                raise ValueError("keys_doc_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        key_fingerprint: None | str
        key_fingerprint = self.key_fingerprint

        if self.keys_doc_version is not None:
            if not isinstance(self.keys_doc_version, int) or isinstance(self.keys_doc_version, bool):
                raise TypeError("Expected an integer for keys_doc_version")
            if self.keys_doc_version < 0:
                raise ValueError("keys_doc_version must be >= 0")
            if self.keys_doc_version > 18446744073709551615:
                raise ValueError("keys_doc_version must be <= 18446744073709551615")
        keys_doc_version: int | None
        keys_doc_version = self.keys_doc_version

        signature_present = self.signature_present

        verdict = self.verdict

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["key_fingerprint"] = key_fingerprint
        field_dict["keys_doc_version"] = keys_doc_version
        field_dict["signature_present"] = signature_present
        field_dict["verdict"] = verdict

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginTrustView.from_dict requires a mapping")
        d = dict(src_dict)

        key_fingerprint = _parse_key_fingerprint(d.pop("key_fingerprint"))

        keys_doc_version = _parse_keys_doc_version(d.pop("keys_doc_version"))

        if keys_doc_version is not None:
            if not isinstance(keys_doc_version, int) or isinstance(keys_doc_version, bool):
                raise TypeError("Expected an integer for keys_doc_version")
            if keys_doc_version < 0:
                raise ValueError("keys_doc_version must be >= 0")
            if keys_doc_version > 18446744073709551615:
                raise ValueError("keys_doc_version must be <= 18446744073709551615")

        signature_present = d.pop("signature_present")
        if not isinstance(signature_present, bool):
            raise TypeError("Expected a boolean for signature_present")

        verdict = d.pop("verdict")
        if not isinstance(verdict, str):
            raise TypeError("Expected a string for verdict")

        if cls is PluginTrustView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_trust_view = cls(
                key_fingerprint,
                keys_doc_version,
                signature_present,
                verdict,
            )
        else:
            plugin_trust_view = cls(
                key_fingerprint=key_fingerprint,
                keys_doc_version=keys_doc_version,
                signature_present=signature_present,
                verdict=verdict,
            )

        if d or cls is not PluginTrustView:
            plugin_trust_view.additional_properties = d
        return plugin_trust_view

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
