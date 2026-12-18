from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="BillingEra")


def _parse_entry_id(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for entry_id")
    return cast("None | str", data)


@_attrs_define(repr=False)
class BillingEra:
    """Exact captured monetary era; an absent entry remains unknown.

    Attributes:
        effective_from (int): Original entry effective date in milliseconds.
        entry_id (None | str): Original 24-hex entry identity.
    """

    effective_from: int

    entry_id: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")
        effective_from = self.effective_from

        entry_id: None | str
        entry_id = self.entry_id

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["effective_from"] = effective_from
        field_dict["entry_id"] = entry_id

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BillingEra.from_dict requires a mapping")
        d = dict(src_dict)
        effective_from = d.pop("effective_from")
        if not isinstance(effective_from, int) or isinstance(effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")

        entry_id = _parse_entry_id(d.pop("entry_id"))

        if cls is BillingEra:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            billing_era = cls(
                effective_from,
                entry_id,
            )
        else:
            billing_era = cls(
                effective_from=effective_from,
                entry_id=entry_id,
            )

        if d or cls is not BillingEra:
            billing_era.additional_properties = d
        return billing_era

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
