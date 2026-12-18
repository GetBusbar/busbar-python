from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="WhoamiRate")


@_attrs_define(repr=False)
class WhoamiRate:
    """One admin rate budget: its limit, the window it is counted over and what is left of it.

    Attributes:
        limit (int): Admitted requests per window; `0` marks a class that is not metered.
        remaining (int): What this principal has left in the current window.
        window_s (int): The window, seconds.
    """

    limit: int

    remaining: int

    window_s: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.limit, int) or isinstance(self.limit, bool):
            raise TypeError("Expected an integer for limit")
        if self.limit < 0:
            raise ValueError("limit must be >= 0")
        if self.limit > 4294967295:
            raise ValueError("limit must be <= 4294967295")
        if not isinstance(self.remaining, int) or isinstance(self.remaining, bool):
            raise TypeError("Expected an integer for remaining")
        if self.remaining < 0:
            raise ValueError("remaining must be >= 0")
        if self.remaining > 4294967295:
            raise ValueError("remaining must be <= 4294967295")
        if not isinstance(self.window_s, int) or isinstance(self.window_s, bool):
            raise TypeError("Expected an integer for window_s")
        if self.window_s < 0:
            raise ValueError("window_s must be >= 0")
        if self.window_s > 18446744073709551615:
            raise ValueError("window_s must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.limit, int) or isinstance(self.limit, bool):
            raise TypeError("Expected an integer for limit")
        if self.limit < 0:
            raise ValueError("limit must be >= 0")
        if self.limit > 4294967295:
            raise ValueError("limit must be <= 4294967295")
        limit = self.limit

        if not isinstance(self.remaining, int) or isinstance(self.remaining, bool):
            raise TypeError("Expected an integer for remaining")
        if self.remaining < 0:
            raise ValueError("remaining must be >= 0")
        if self.remaining > 4294967295:
            raise ValueError("remaining must be <= 4294967295")
        remaining = self.remaining

        if not isinstance(self.window_s, int) or isinstance(self.window_s, bool):
            raise TypeError("Expected an integer for window_s")
        if self.window_s < 0:
            raise ValueError("window_s must be >= 0")
        if self.window_s > 18446744073709551615:
            raise ValueError("window_s must be <= 18446744073709551615")
        window_s = self.window_s

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["limit"] = limit
        field_dict["remaining"] = remaining
        field_dict["window_s"] = window_s

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("WhoamiRate.from_dict requires a mapping")
        d = dict(src_dict)
        limit = d.pop("limit")
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("Expected an integer for limit")
        if limit < 0:
            raise ValueError("limit must be >= 0")
        if limit > 4294967295:
            raise ValueError("limit must be <= 4294967295")

        remaining = d.pop("remaining")
        if not isinstance(remaining, int) or isinstance(remaining, bool):
            raise TypeError("Expected an integer for remaining")
        if remaining < 0:
            raise ValueError("remaining must be >= 0")
        if remaining > 4294967295:
            raise ValueError("remaining must be <= 4294967295")

        window_s = d.pop("window_s")
        if not isinstance(window_s, int) or isinstance(window_s, bool):
            raise TypeError("Expected an integer for window_s")
        if window_s < 0:
            raise ValueError("window_s must be >= 0")
        if window_s > 18446744073709551615:
            raise ValueError("window_s must be <= 18446744073709551615")

        if cls is WhoamiRate:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            whoami_rate = cls(
                limit,
                remaining,
                window_s,
            )
        else:
            whoami_rate = cls(
                limit=limit,
                remaining=remaining,
                window_s=window_s,
            )

        if d or cls is not WhoamiRate:
            whoami_rate.additional_properties = d
        return whoami_rate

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
