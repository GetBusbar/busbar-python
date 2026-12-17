from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigInputPlaneRouteMedia")


@_attrs_define(repr=False)
class ConfigInputPlaneRouteMedia:
    """The route's datagram listener: the address each of its media sessions binds its own UDP port on. Absent: the route
    opens no media session.

        Attributes:
            listen (str): An IP address with no port (each media session binds port 0 on it).
    """

    listen: str

    def to_dict(self) -> dict[str, Any]:
        listen = self.listen

        field_dict: dict[str, Any] = {
            "listen": listen,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputPlaneRouteMedia.from_dict requires a mapping")
        d = dict(src_dict)
        listen = d.pop("listen")
        if not isinstance(listen, str):
            raise TypeError("Expected a string for listen")

        if d:
            raise ValueError("Unexpected fields for ConfigInputPlaneRouteMedia")
        config_input_plane_route_media = cls(
            listen=listen,
        )

        return config_input_plane_route_media
