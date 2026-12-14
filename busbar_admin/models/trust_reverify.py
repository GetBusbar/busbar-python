from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TrustReverify")


@_attrs_define(repr=False)
class TrustReverify:
    """
    Attributes:
        recovery_backoff_ms (int): The longest recovery backoff across counterparties; 0 when there are none.
        ttl_ms (int): The shortest re-verify TTL across counterparties; 0 when there are none.
    """

    recovery_backoff_ms: int

    ttl_ms: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recovery_backoff_ms = self.recovery_backoff_ms

        ttl_ms = self.ttl_ms

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["recovery_backoff_ms"] = recovery_backoff_ms
        field_dict["ttl_ms"] = ttl_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("TrustReverify.from_dict requires a mapping")
        d = dict(src_dict)
        recovery_backoff_ms = d.pop("recovery_backoff_ms")
        if not isinstance(recovery_backoff_ms, int) or isinstance(recovery_backoff_ms, bool):
            raise TypeError("Expected an integer for recovery_backoff_ms")

        ttl_ms = d.pop("ttl_ms")
        if not isinstance(ttl_ms, int) or isinstance(ttl_ms, bool):
            raise TypeError("Expected an integer for ttl_ms")

        if cls is TrustReverify:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            trust_reverify = cls(
                recovery_backoff_ms,
                ttl_ms,
            )
        else:
            trust_reverify = cls(
                recovery_backoff_ms=recovery_backoff_ms,
                ttl_ms=ttl_ms,
            )

        if d or cls is not TrustReverify:
            trust_reverify.additional_properties = d
        return trust_reverify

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
