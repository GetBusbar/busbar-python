from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="WhoamiCredential")


def _parse_expires_at(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for expires_at")
    return cast("int | None", data)


def _parse_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for id")
    return cast("None | str", data)


def _parse_provider(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for provider")
    return cast("None | str", data)


@_attrs_define(repr=False)
class WhoamiCredential:
    """The credential behind the caller.

    Attributes:
        expires_at (int | None): The credential's expiry, Unix seconds; `null` when it states none.
        id (None | str): The key id for a `key`, the principal id for an `identity_provider`; `null` otherwise.
        kind (str): `operator`, `key` or `identity_provider`.
        provider (None | str): The provider that identified the caller; `null` for a key.
    """

    expires_at: int | None

    id: None | str

    kind: str

    provider: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.expires_at is not None:
            if not isinstance(self.expires_at, int) or isinstance(self.expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if self.expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if self.expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if self.expires_at is not None:
            if not isinstance(self.expires_at, int) or isinstance(self.expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if self.expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if self.expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")
        expires_at: int | None
        expires_at = self.expires_at

        id: None | str
        id = self.id

        kind = self.kind

        provider: None | str
        provider = self.provider

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["expires_at"] = expires_at
        field_dict["id"] = id
        field_dict["kind"] = kind
        field_dict["provider"] = provider

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("WhoamiCredential.from_dict requires a mapping")
        d = dict(src_dict)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        if expires_at is not None:
            if not isinstance(expires_at, int) or isinstance(expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

        id = _parse_id(d.pop("id"))

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        provider = _parse_provider(d.pop("provider"))

        if cls is WhoamiCredential:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            whoami_credential = cls(
                expires_at,
                id,
                kind,
                provider,
            )
        else:
            whoami_credential = cls(
                expires_at=expires_at,
                id=id,
                kind=kind,
                provider=provider,
            )

        if d or cls is not WhoamiCredential:
            whoami_credential.additional_properties = d
        return whoami_credential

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
