from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="DescribeHealthItem")


@_attrs_define(repr=False)
class DescribeHealthItem:
    """
    Attributes:
        check (str): What was checked
        detail (Any): What core read
        observed_at (int): When it was observed, Unix seconds
        plugin_diag (Any): The plugin's diagnostic; null when it gave none
        status (str): `ok` or `failed`
        text (Any): The plugin's own words; null when it gave none
    """

    check: str

    detail: Any

    observed_at: int

    plugin_diag: Any

    status: str

    text: Any

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.observed_at, int) or isinstance(self.observed_at, bool):
            raise TypeError("Expected an integer for observed_at")
        if self.observed_at < 0:
            raise ValueError("observed_at must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        check = self.check

        detail = self.detail

        if not isinstance(self.observed_at, int) or isinstance(self.observed_at, bool):
            raise TypeError("Expected an integer for observed_at")
        if self.observed_at < 0:
            raise ValueError("observed_at must be >= 0")
        observed_at = self.observed_at

        plugin_diag = self.plugin_diag

        status = self.status

        text = self.text

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["check"] = check
        field_dict["detail"] = detail
        field_dict["observed_at"] = observed_at
        field_dict["plugin_diag"] = plugin_diag
        field_dict["status"] = status
        field_dict["text"] = text

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeHealthItem.from_dict requires a mapping")
        d = dict(src_dict)
        check = d.pop("check")
        if not isinstance(check, str):
            raise TypeError("Expected a string for check")

        detail = d.pop("detail")

        observed_at = d.pop("observed_at")
        if not isinstance(observed_at, int) or isinstance(observed_at, bool):
            raise TypeError("Expected an integer for observed_at")
        if observed_at < 0:
            raise ValueError("observed_at must be >= 0")

        plugin_diag = d.pop("plugin_diag")

        status = d.pop("status")
        if not isinstance(status, str):
            raise TypeError("Expected a string for status")

        text = d.pop("text")

        if cls is DescribeHealthItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_health_item = cls(
                check,
                detail,
                observed_at,
                plugin_diag,
                status,
                text,
            )
        else:
            describe_health_item = cls(
                check=check,
                detail=detail,
                observed_at=observed_at,
                plugin_diag=plugin_diag,
                status=status,
                text=text,
            )

        if d or cls is not DescribeHealthItem:
            describe_health_item.additional_properties = d
        return describe_health_item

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
