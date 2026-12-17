from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="RateHistoryPlaneFees")


@_attrs_define(repr=False)
class RateHistoryPlaneFees:
    """One plane's fees, in minor units of the cost unit, as decimal text.

    Attributes:
        per_request_minor (str): Charged once per billable request of the plane, in minor units.
        per_session_minor (str): Charged once per session the plane opens, in minor units.
        plane (str): The plane registry key.
    """

    per_request_minor: str

    per_session_minor: str

    plane: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        per_request_minor = self.per_request_minor

        per_session_minor = self.per_session_minor

        plane = self.plane

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["per_request_minor"] = per_request_minor
        field_dict["per_session_minor"] = per_session_minor
        field_dict["plane"] = plane

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RateHistoryPlaneFees.from_dict requires a mapping")
        d = dict(src_dict)
        per_request_minor = d.pop("per_request_minor")
        if not isinstance(per_request_minor, str):
            raise TypeError("Expected a string for per_request_minor")

        per_session_minor = d.pop("per_session_minor")
        if not isinstance(per_session_minor, str):
            raise TypeError("Expected a string for per_session_minor")

        plane = d.pop("plane")
        if not isinstance(plane, str):
            raise TypeError("Expected a string for plane")

        if cls is RateHistoryPlaneFees:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rate_history_plane_fees = cls(
                per_request_minor,
                per_session_minor,
                plane,
            )
        else:
            rate_history_plane_fees = cls(
                per_request_minor=per_request_minor,
                per_session_minor=per_session_minor,
                plane=plane,
            )

        if d or cls is not RateHistoryPlaneFees:
            rate_history_plane_fees.additional_properties = d
        return rate_history_plane_fees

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
