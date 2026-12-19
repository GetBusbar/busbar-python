from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="TrustKeyReq")


def _validate_expected_digest(value: Any) -> None:
    if value is None:
        return
    if not isinstance(value, str):
        raise TypeError("Expected a string for expected_digest")
    if re.search("\\S", value) is None:
        raise ValueError("Invalid value for expected_digest")


def _parse_expected_digest(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for expected_digest")
    return cast("None | str", data)


@_attrs_define(repr=False)
class TrustKeyReq:
    """`POST /trust/approve` and `/trust/revoke`: the trust key decided.

    Attributes:
        expected_digest (None | str): Required: the digest the operator reviewed from `GET /trust` (TRUST-ADMIN-
            PRODUCER-DESIGN
            r3 §4.1). Approve: exactly the key's current `seen`; `null` only while it was never
            sighted. Revoke: the current `seen` or the current `approved`; `null` matches a null one of
            them. Omitted: 428 `reviewed_digest_required`. Anything else: 409 `reviewed_digest_stale`,
            and nothing changes.
        key (str): `<instance>/<counterparty>[/<item>]`, as `GET /trust` lists it.
    """

    expected_digest: None | str

    key: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_expected_digest(self.expected_digest)

    def to_dict(self) -> dict[str, Any]:
        _validate_expected_digest(self.expected_digest)
        expected_digest: None | str
        expected_digest = self.expected_digest

        key = self.key

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["expected_digest"] = expected_digest
        field_dict["key"] = key

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("TrustKeyReq.from_dict requires a mapping")
        d = dict(src_dict)

        expected_digest = _parse_expected_digest(d.pop("expected_digest"))

        key = d.pop("key")
        if not isinstance(key, str):
            raise TypeError("Expected a string for key")

        if cls is TrustKeyReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            trust_key_req = cls(
                expected_digest,
                key,
            )
        else:
            trust_key_req = cls(
                expected_digest=expected_digest,
                key=key,
            )

        if d or cls is not TrustKeyReq:
            trust_key_req.additional_properties = d
        return trust_key_req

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
