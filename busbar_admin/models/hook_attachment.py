from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="HookAttachment")


def _parse_instance(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for instance")
    return cast("None | str", data)


@_attrs_define(repr=False)
class HookAttachment:
    """One place a hook is attached (ADMIN-API-1.6 §8). `target` is `<root term>` (every member
    set of a plane), `<root term>.<set>`, `<section>` (a plane section's own list) or
    `<section>.<instance>` (one plane instance's list); the same string is the `{target}` of
    `PUT|DELETE /hooks/{name}/attachments/{target}`.

        Attributes:
            instance (None | str): The plane instance, for `<section>.<instance>`; null for `<root term>` and `<root
                term>.<set>`.
            position (int): Zero-based place in the target's list; the list is the firing order.
            target (str):
    """

    instance: None | str

    position: int

    target: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.position, int) or isinstance(self.position, bool):
            raise TypeError("Expected an integer for position")
        if self.position < 0:
            raise ValueError("position must be >= 0")
        if self.position > 4294967295:
            raise ValueError("position must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        instance: None | str
        instance = self.instance

        if not isinstance(self.position, int) or isinstance(self.position, bool):
            raise TypeError("Expected an integer for position")
        if self.position < 0:
            raise ValueError("position must be >= 0")
        if self.position > 4294967295:
            raise ValueError("position must be <= 4294967295")
        position = self.position

        target = self.target

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["instance"] = instance
        field_dict["position"] = position
        field_dict["target"] = target

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookAttachment.from_dict requires a mapping")
        d = dict(src_dict)

        instance = _parse_instance(d.pop("instance"))

        position = d.pop("position")
        if not isinstance(position, int) or isinstance(position, bool):
            raise TypeError("Expected an integer for position")
        if position < 0:
            raise ValueError("position must be >= 0")
        if position > 4294967295:
            raise ValueError("position must be <= 4294967295")

        target = d.pop("target")
        if not isinstance(target, str):
            raise TypeError("Expected a string for target")

        if cls is HookAttachment:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_attachment = cls(
                instance,
                position,
                target,
            )
        else:
            hook_attachment = cls(
                instance=instance,
                position=position,
                target=target,
            )

        if d or cls is not HookAttachment:
            hook_attachment.additional_properties = d
        return hook_attachment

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
