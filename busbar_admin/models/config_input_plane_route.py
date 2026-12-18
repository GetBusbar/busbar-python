from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset, _has_unique_items, to_standard_json

if TYPE_CHECKING:
    from ..models.config_input_plane_route_media import ConfigInputPlaneRouteMedia


T = TypeVar("T", bound="ConfigInputPlaneRoute")


@_attrs_define(repr=False)
class ConfigInputPlaneRoute:
    """
    Attributes:
        allow_unread_output (bool | Unset): Permit explicitly declared unread output on this route. Stated text is still
            screened; missing OUTPUT without OUTPUT_UNREAD is refused. Default: False.
        audience (str | Unset):
        auth_instances (list[str] | Unset):
        media (ConfigInputPlaneRouteMedia | Unset): The route's datagram listener: the address each of its media
            sessions binds its own UDP port on. Absent: the route opens no media session.
    """

    allow_unread_output: bool | Unset = False

    audience: str | Unset = UNSET

    auth_instances: list[str] | Unset = UNSET

    media: ConfigInputPlaneRouteMedia | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.auth_instances, Unset):
            if not isinstance(self.auth_instances, list):
                raise TypeError("Expected a list for auth_instances")
            if len(self.auth_instances) < 1:
                raise ValueError("auth_instances must contain at least 1 item(s)")
            if not _has_unique_items(self.auth_instances):
                raise ValueError("auth_instances must contain unique items")

    def to_dict(self) -> dict[str, Any]:
        allow_unread_output = self.allow_unread_output

        audience = self.audience

        auth_instances: list[str] | Unset = UNSET
        if not isinstance(self.auth_instances, Unset):
            if not isinstance(self.auth_instances, list):
                raise TypeError("Expected a list for auth_instances")
            if len(self.auth_instances) < 1:
                raise ValueError("auth_instances must contain at least 1 item(s)")
            if not _has_unique_items(self.auth_instances):
                raise ValueError("auth_instances must contain unique items")
            auth_instances = self.auth_instances

        media: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = self.media.to_dict()

        field_dict: dict[str, Any] = {}
        if not isinstance(allow_unread_output, Unset):
            field_dict["allow_unread_output"] = allow_unread_output
        if not isinstance(audience, Unset):
            field_dict["audience"] = audience
        if not isinstance(auth_instances, Unset):
            field_dict["auth_instances"] = auth_instances
        if not isinstance(media, Unset):
            field_dict["media"] = media

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputPlaneRoute.from_dict requires a mapping")
        d = dict(src_dict)
        allow_unread_output = d.pop("allow_unread_output", UNSET)
        if not isinstance(allow_unread_output, Unset) and (not isinstance(allow_unread_output, bool)):
            raise TypeError("Expected a boolean for allow_unread_output")

        audience = d.pop("audience", UNSET)
        if not isinstance(audience, Unset) and (not isinstance(audience, str)):
            raise TypeError("Expected a string for audience")

        _auth_instances = d.pop("auth_instances", UNSET)
        auth_instances: list[str] | Unset = UNSET
        if _auth_instances is not UNSET:
            if not isinstance(_auth_instances, list):
                raise TypeError("Expected a list for auth_instances")
            if not all(isinstance(item, str) for item in _auth_instances):
                raise TypeError("Invalid list element for auth_instances")
            auth_instances = cast("list[str]", _auth_instances)
            if len(auth_instances) < 1:
                raise ValueError("auth_instances must contain at least 1 item(s)")
            if not _has_unique_items(auth_instances):
                raise ValueError("auth_instances must contain unique items")

        _media = d.pop("media", UNSET)
        media: ConfigInputPlaneRouteMedia | Unset
        if isinstance(_media, Unset):
            media = UNSET
        else:
            media = ConfigInputPlaneRouteMedia.from_dict(_media)

        if d:
            raise ValueError("Unexpected fields for ConfigInputPlaneRoute")
        if cls is ConfigInputPlaneRoute:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_plane_route = cls(
                allow_unread_output,
                audience,
                auth_instances,
                media,
            )
        else:
            config_input_plane_route = cls(
                allow_unread_output=allow_unread_output,
                audience=audience,
                auth_instances=auth_instances,
                media=media,
            )

        return config_input_plane_route


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_input_plane_route_media import ConfigInputPlaneRouteMedia
