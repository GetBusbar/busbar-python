from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.hook_position_word import HookPositionWord
from ..types import to_standard_json

T = TypeVar("T", bound="HookAttachRequest")


def _parse_position(data: object) -> HookPositionWord | int:
    try:
        if isinstance(data, str):
            componentsschemas_hook_position_type_0 = HookPositionWord(data)

            return componentsschemas_hook_position_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for position")
    return cast("HookPositionWord | int", data)


@_attrs_define(repr=False)
class HookAttachRequest:
    """The `PUT /hooks/{name}/attachments/{target}` body.

    Attributes:
        position (HookPositionWord | int): Where in the target's list: the word `last`, or a zero-based place.
    """

    position: HookPositionWord | int

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.position, int) or isinstance(self.position, bool):
            raise TypeError("Expected an integer for position")
        if self.position < 0:
            raise ValueError("position must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.position, int) or isinstance(self.position, bool):
            raise TypeError("Expected an integer for position")
        if self.position < 0:
            raise ValueError("position must be >= 0")
        position: int | str
        if isinstance(self.position, HookPositionWord):
            position = self.position.value
        else:
            position = self.position

        field_dict: dict[str, Any] = {
            "position": position,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookAttachRequest.from_dict requires a mapping")
        d = dict(src_dict)

        position = _parse_position(d.pop("position"))

        if not isinstance(position, int) or isinstance(position, bool):
            raise TypeError("Expected an integer for position")
        if position < 0:
            raise ValueError("position must be >= 0")

        if d:
            raise ValueError("Unexpected fields for HookAttachRequest")
        hook_attach_request = cls(
            position=position,
        )

        return hook_attach_request
