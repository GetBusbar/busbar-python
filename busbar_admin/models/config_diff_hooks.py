from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigDiffHooks")


@_attrs_define(repr=False)
class ConfigDiffHooks:
    """The `hooks` object of a `GET /config/diff`: hook names added / removed / changed between the two
    versions.

        Attributes:
            added (list[str]):
            changed (list[str]):
            removed (list[str]):
    """

    added: list[str]

    changed: list[str]

    removed: list[str]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        added = self.added

        changed = self.changed

        removed = self.removed

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["added"] = added
        field_dict["changed"] = changed
        field_dict["removed"] = removed

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigDiffHooks.from_dict requires a mapping")
        d = dict(src_dict)
        _added = d.pop("added")
        if not isinstance(_added, list):
            raise TypeError("Expected a list for added")
        if not all(isinstance(item, str) for item in _added):
            raise TypeError("Invalid list element for added")
        added = cast("list[str]", _added)

        _changed = d.pop("changed")
        if not isinstance(_changed, list):
            raise TypeError("Expected a list for changed")
        if not all(isinstance(item, str) for item in _changed):
            raise TypeError("Invalid list element for changed")
        changed = cast("list[str]", _changed)

        _removed = d.pop("removed")
        if not isinstance(_removed, list):
            raise TypeError("Expected a list for removed")
        if not all(isinstance(item, str) for item in _removed):
            raise TypeError("Invalid list element for removed")
        removed = cast("list[str]", _removed)

        if cls is ConfigDiffHooks:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_diff_hooks = cls(
                added,
                changed,
                removed,
            )
        else:
            config_diff_hooks = cls(
                added=added,
                changed=changed,
                removed=removed,
            )

        if d or cls is not ConfigDiffHooks:
            config_diff_hooks.additional_properties = d
        return config_diff_hooks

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
