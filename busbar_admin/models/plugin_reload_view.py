from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.plugin_view import PluginView


T = TypeVar("T", bound="PluginReloadView")


def _parse_operation_key(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for operation_key")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class PluginReloadView:
    """The result of re-scanning the plugins directory (`POST /api/v1/admin/plugins/reload`): the
    current dynamic-library inventory, each with its ABI-validity. Reconciles the reported set to the
    folder (the folder is the source of truth), exactly as `config/reload` reconciles config to disk.
    A store change still applies on the next store (re)load, not as a hot swap.

        Attributes:
            note (str): A human note on when a store change actually takes effect.
            plugins (list[PluginView]): The dynamic-library plugins now present in the directory, sorted by filename.
            operation_key (None | str | Unset): The `Idempotency-Key` this reload was sent with: `GET /operations/{key}`
                reads its
                record. Omitted when the request carried none.
    """

    note: str

    plugins: list[PluginView]

    operation_key: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        note = self.note

        plugins = [plugins_item_data.to_dict() for plugins_item_data in self.plugins]

        operation_key: None | str | Unset
        if isinstance(self.operation_key, Unset):
            operation_key = UNSET
        else:
            operation_key = self.operation_key

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["note"] = note
        field_dict["plugins"] = plugins
        if not isinstance(operation_key, Unset):
            field_dict["operation_key"] = operation_key

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginReloadView.from_dict requires a mapping")
        d = dict(src_dict)
        note = d.pop("note")
        if not isinstance(note, str):
            raise TypeError("Expected a string for note")

        _plugins = d.pop("plugins")
        if not isinstance(_plugins, list):
            raise TypeError("Expected a list for plugins")
        plugins = [PluginView.from_dict(plugins_item_data) for plugins_item_data in _plugins]

        operation_key = _parse_operation_key(d.pop("operation_key", UNSET))

        if cls is PluginReloadView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_reload_view = cls(
                note,
                plugins,
                operation_key,
            )
        else:
            plugin_reload_view = cls(
                note=note,
                plugins=plugins,
                operation_key=operation_key,
            )

        if d or cls is not PluginReloadView:
            plugin_reload_view.additional_properties = d
        return plugin_reload_view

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
from ..models.plugin_view import PluginView
