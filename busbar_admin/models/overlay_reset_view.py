from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="OverlayResetView")


@_attrs_define(repr=False)
class OverlayResetView:
    """`DELETE /overlay/{section}`, per-section overlay reset result: the section reverted, the
    resulting config version, and whether anything changed (`false` = the section had no overlay state,
    an idempotent no-op).

        Attributes:
            changed (bool): `true` when the reset discarded overlay mutations; `false` for an already-empty section.
            config_version (int):
            reset (str): The section that was reset. This endpoint's `section` path parameter enumerates the valid
                set; it is deliberately not restated here, because the hand-written copy that used to sit on
                this line went stale the moment a section was added.
    """

    changed: bool

    config_version: int

    reset: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        changed = self.changed

        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        config_version = self.config_version

        reset = self.reset

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["changed"] = changed
        field_dict["config_version"] = config_version
        field_dict["reset"] = reset

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("OverlayResetView.from_dict requires a mapping")
        d = dict(src_dict)
        changed = d.pop("changed")
        if not isinstance(changed, bool):
            raise TypeError("Expected a boolean for changed")

        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        reset = d.pop("reset")
        if not isinstance(reset, str):
            raise TypeError("Expected a string for reset")

        if cls is OverlayResetView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            overlay_reset_view = cls(
                changed,
                config_version,
                reset,
            )
        else:
            overlay_reset_view = cls(
                changed=changed,
                config_version=config_version,
                reset=reset,
            )

        if d or cls is not OverlayResetView:
            overlay_reset_view.additional_properties = d
        return overlay_reset_view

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
