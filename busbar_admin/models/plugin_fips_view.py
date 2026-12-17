from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="PluginFipsView")


def _parse_notice(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for notice")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class PluginFipsView:
    """FIPS compliance classification of a plugin under a FIPS crypto backend.

    Attributes:
        compliant (bool): Whether the plugin is verified FIPS-compliant under the active FIPS module.
        status (str): Compliance tier: `"fips_verified"`, `"known_non_fips"`, or `"unverified"`.
        notice (None | str | Unset): Compliance callout when non-compliant (`None` when `compliant` is true).
    """

    compliant: bool

    status: str

    notice: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        compliant = self.compliant

        status = self.status

        notice: None | str | Unset
        if isinstance(self.notice, Unset):
            notice = UNSET
        else:
            notice = self.notice

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["compliant"] = compliant
        field_dict["status"] = status
        if not isinstance(notice, Unset):
            field_dict["notice"] = notice

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginFipsView.from_dict requires a mapping")
        d = dict(src_dict)
        compliant = d.pop("compliant")
        if not isinstance(compliant, bool):
            raise TypeError("Expected a boolean for compliant")

        status = d.pop("status")
        if not isinstance(status, str):
            raise TypeError("Expected a string for status")

        notice = _parse_notice(d.pop("notice", UNSET))

        if cls is PluginFipsView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_fips_view = cls(
                compliant,
                status,
                notice,
            )
        else:
            plugin_fips_view = cls(
                compliant=compliant,
                status=status,
                notice=notice,
            )

        if d or cls is not PluginFipsView:
            plugin_fips_view.additional_properties = d
        return plugin_fips_view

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
