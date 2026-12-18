from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="AmendRateHistoryView")


def _parse_effective_until(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for effective_until")
    return cast("int | None", data)


@_attrs_define(repr=False)
class AmendRateHistoryView:
    """`POST /ledger/amend-rate-history`'s answer: the history entry an invoice will cite. It names no
    figure — the corrected rates go into the rate card, never into the answer.

        Attributes:
            amended_at (int): When the correction was appended, in milliseconds.
            effective_from (int):
            effective_until (int | None):
            history_seq (int): The history sequence number the correction was appended at.
            reason_sha256 (str): The SHA-256 of the reason, as hex.
    """

    amended_at: int

    effective_from: int

    effective_until: int | None

    history_seq: int

    reason_sha256: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.amended_at, int) or isinstance(self.amended_at, bool):
            raise TypeError("Expected an integer for amended_at")
        if self.amended_at < 0:
            raise ValueError("amended_at must be >= 0")
        if self.amended_at > 18446744073709551615:
            raise ValueError("amended_at must be <= 18446744073709551615")
        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")
        if self.effective_until is not None:
            if not isinstance(self.effective_until, int) or isinstance(self.effective_until, bool):
                raise TypeError("Expected an integer for effective_until")
            if self.effective_until < 0:
                raise ValueError("effective_until must be >= 0")
            if self.effective_until > 18446744073709551615:
                raise ValueError("effective_until must be <= 18446744073709551615")
        if not isinstance(self.history_seq, int) or isinstance(self.history_seq, bool):
            raise TypeError("Expected an integer for history_seq")
        if self.history_seq < 0:
            raise ValueError("history_seq must be >= 0")
        if self.history_seq > 18446744073709551615:
            raise ValueError("history_seq must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.amended_at, int) or isinstance(self.amended_at, bool):
            raise TypeError("Expected an integer for amended_at")
        if self.amended_at < 0:
            raise ValueError("amended_at must be >= 0")
        if self.amended_at > 18446744073709551615:
            raise ValueError("amended_at must be <= 18446744073709551615")
        amended_at = self.amended_at

        if not isinstance(self.effective_from, int) or isinstance(self.effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if self.effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if self.effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")
        effective_from = self.effective_from

        if self.effective_until is not None:
            if not isinstance(self.effective_until, int) or isinstance(self.effective_until, bool):
                raise TypeError("Expected an integer for effective_until")
            if self.effective_until < 0:
                raise ValueError("effective_until must be >= 0")
            if self.effective_until > 18446744073709551615:
                raise ValueError("effective_until must be <= 18446744073709551615")
        effective_until: int | None
        effective_until = self.effective_until

        if not isinstance(self.history_seq, int) or isinstance(self.history_seq, bool):
            raise TypeError("Expected an integer for history_seq")
        if self.history_seq < 0:
            raise ValueError("history_seq must be >= 0")
        if self.history_seq > 18446744073709551615:
            raise ValueError("history_seq must be <= 18446744073709551615")
        history_seq = self.history_seq

        reason_sha256 = self.reason_sha256

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["amended_at"] = amended_at
        field_dict["effective_from"] = effective_from
        field_dict["effective_until"] = effective_until
        field_dict["history_seq"] = history_seq
        field_dict["reason_sha256"] = reason_sha256

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AmendRateHistoryView.from_dict requires a mapping")
        d = dict(src_dict)
        amended_at = d.pop("amended_at")
        if not isinstance(amended_at, int) or isinstance(amended_at, bool):
            raise TypeError("Expected an integer for amended_at")
        if amended_at < 0:
            raise ValueError("amended_at must be >= 0")
        if amended_at > 18446744073709551615:
            raise ValueError("amended_at must be <= 18446744073709551615")

        effective_from = d.pop("effective_from")
        if not isinstance(effective_from, int) or isinstance(effective_from, bool):
            raise TypeError("Expected an integer for effective_from")
        if effective_from < 0:
            raise ValueError("effective_from must be >= 0")
        if effective_from > 18446744073709551615:
            raise ValueError("effective_from must be <= 18446744073709551615")

        effective_until = _parse_effective_until(d.pop("effective_until"))

        if effective_until is not None:
            if not isinstance(effective_until, int) or isinstance(effective_until, bool):
                raise TypeError("Expected an integer for effective_until")
            if effective_until < 0:
                raise ValueError("effective_until must be >= 0")
            if effective_until > 18446744073709551615:
                raise ValueError("effective_until must be <= 18446744073709551615")

        history_seq = d.pop("history_seq")
        if not isinstance(history_seq, int) or isinstance(history_seq, bool):
            raise TypeError("Expected an integer for history_seq")
        if history_seq < 0:
            raise ValueError("history_seq must be >= 0")
        if history_seq > 18446744073709551615:
            raise ValueError("history_seq must be <= 18446744073709551615")

        reason_sha256 = d.pop("reason_sha256")
        if not isinstance(reason_sha256, str):
            raise TypeError("Expected a string for reason_sha256")

        if cls is AmendRateHistoryView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            amend_rate_history_view = cls(
                amended_at,
                effective_from,
                effective_until,
                history_seq,
                reason_sha256,
            )
        else:
            amend_rate_history_view = cls(
                amended_at=amended_at,
                effective_from=effective_from,
                effective_until=effective_until,
                history_seq=history_seq,
                reason_sha256=reason_sha256,
            )

        if d or cls is not AmendRateHistoryView:
            amend_rate_history_view.additional_properties = d
        return amend_rate_history_view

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
