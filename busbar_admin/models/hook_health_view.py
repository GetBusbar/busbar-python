from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.hook_transport_view import HookTransportView


T = TypeVar("T", bound="HookHealthView")


def _parse_detail(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for detail")
    return cast("None | str", data)


def _parse_reachable(data: object) -> bool | None:
    if data is None:
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for reachable")
    return cast("bool | None", data)


@_attrs_define(repr=False)
class HookHealthView:
    """The live health of one hook's transport (`GET /api/v1/admin/hooks/{name}/health`). Checks
    whether the hook resolves to a LOADED `kind: hook` plugin in the process's plugin registry;
    this is a plugin-LOAD status check, not a network reachability probe: it never opens a
    connection, and it cannot tell you whether a `kind: hook` plugin's own configured external
    endpoint (a URL in the plugin's settings) is actually reachable, only that the
    plugin itself is loaded. Never fires the hook. Additive-only.

        Attributes:
            detail (None | str): A short human note on the resolution (why `false`, or the resolved plugin's kind). Never a
                secret.
            name (str):
            reachable (bool | None): `Some(true)` = resolves to a loaded `kind: hook` plugin; `Some(false)` = it does not
                (wrong kind, or not installed/loaded), always `Some`, never `None`, as of 1.5.0's
                in-process plugin loading.
            transport (HookTransportView): The transport half of a `HookView`. As of 1.5.0 a hook is EITHER a compiled-in
                kind (no
                transport at all) or a signed `kind: hook` dlopen'd plugin (`target` = the plugin NAME, not a
                socket path or URL); the retired 1.4.x socket/webhook sidecar transports are gone.
    """

    detail: None | str

    name: str

    reachable: bool | None

    transport: HookTransportView

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail: None | str
        detail = self.detail

        name = self.name

        reachable: bool | None
        reachable = self.reachable

        transport = self.transport.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["detail"] = detail
        field_dict["name"] = name
        field_dict["reachable"] = reachable
        field_dict["transport"] = transport

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookHealthView.from_dict requires a mapping")
        d = dict(src_dict)

        detail = _parse_detail(d.pop("detail"))

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        reachable = _parse_reachable(d.pop("reachable"))

        transport = HookTransportView.from_dict(d.pop("transport"))

        if cls is HookHealthView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_health_view = cls(
                detail,
                name,
                reachable,
                transport,
            )
        else:
            hook_health_view = cls(
                detail=detail,
                name=name,
                reachable=reachable,
                transport=transport,
            )

        if d or cls is not HookHealthView:
            hook_health_view.additional_properties = d
        return hook_health_view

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


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.hook_transport_view import HookTransportView
