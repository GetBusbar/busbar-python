from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigDiffGlobalHooks")


@_attrs_define(repr=False)
class ConfigDiffGlobalHooks:
    """The `global_hooks` delta of a `GET /config/diff`, present only when the global wiring changed.

    Attributes:
        from_ (list[str]):
        to (list[str]):
    """

    from_: list[str]

    to: list[str]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["from"] = from_
        field_dict["to"] = to

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigDiffGlobalHooks.from_dict requires a mapping")
        d = dict(src_dict)
        _from_ = d.pop("from")
        if not isinstance(_from_, list):
            raise TypeError("Expected a list for from")
        if not all(isinstance(item, str) for item in _from_):
            raise TypeError("Invalid list element for from")
        from_ = cast("list[str]", _from_)

        _to = d.pop("to")
        if not isinstance(_to, list):
            raise TypeError("Expected a list for to")
        if not all(isinstance(item, str) for item in _to):
            raise TypeError("Invalid list element for to")
        to = cast("list[str]", _to)

        if cls is ConfigDiffGlobalHooks:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_diff_global_hooks = cls(
                from_,
                to,
            )
        else:
            config_diff_global_hooks = cls(
                from_=from_,
                to=to,
            )

        if d or cls is not ConfigDiffGlobalHooks:
            config_diff_global_hooks.additional_properties = d
        return config_diff_global_hooks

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
