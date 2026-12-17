from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="HookTransportView")


def _parse_target(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for target")
    return cast("None | str", data)


@_attrs_define(repr=False)
class HookTransportView:
    """The transport half of a `HookView`. As of 1.5.0 a hook is EITHER a compiled-in kind (no
    transport at all) or a signed `kind: hook` dlopen'd plugin (`target` = the plugin NAME, not a
    socket path or URL); the retired 1.4.x socket/webhook sidecar transports are gone.

        Attributes:
            kind (str): `"plugin"` for a signed dlopen'd hook plugin, or `"none"` for a hook with no plugin
                transport (compiled-in kinds, or a misconfigured entry).
            target (None | str): The plugin's NAME (not a path or URL). `None` when `kind` is `"none"`.
    """

    kind: str

    target: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        target: None | str
        target = self.target

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["kind"] = kind
        field_dict["target"] = target

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookTransportView.from_dict requires a mapping")
        d = dict(src_dict)
        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        target = _parse_target(d.pop("target"))

        if cls is HookTransportView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_transport_view = cls(
                kind,
                target,
            )
        else:
            hook_transport_view = cls(
                kind=kind,
                target=target,
            )

        if d or cls is not HookTransportView:
            hook_transport_view.additional_properties = d
        return hook_transport_view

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
