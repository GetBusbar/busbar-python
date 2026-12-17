from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.instances_page_items_item_labels import InstancesPageItemsItemLabels
    from ..models.instances_page_items_item_plugin_type_0 import InstancesPageItemsItemPluginType0
    from ..models.instances_page_items_item_state import InstancesPageItemsItemState


T = TypeVar("T", bound="InstancesPageItemsItem")


def _parse_plugin(data: object) -> InstancesPageItemsItemPluginType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            plugin_type_0 = InstancesPageItemsItemPluginType0.from_dict(data)

            return plugin_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for plugin") from _last_err
    raise ValueError("Invalid value for plugin")


@_attrs_define(repr=False)
class InstancesPageItemsItem:
    """
    Attributes:
        etag (str):
        id (str):
        labels (InstancesPageItemsItemLabels):
        name (str):
        plugin (InstancesPageItemsItemPluginType0 | None):
        state (InstancesPageItemsItemState):
    """

    etag: str

    id: str

    labels: InstancesPageItemsItemLabels

    name: str

    plugin: InstancesPageItemsItemPluginType0 | None

    state: InstancesPageItemsItemState

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        etag = self.etag

        id = self.id

        labels = self.labels.to_dict()

        name = self.name

        plugin: dict[str, Any] | None
        if isinstance(self.plugin, InstancesPageItemsItemPluginType0):
            plugin = self.plugin.to_dict()
        else:
            plugin = self.plugin

        state = self.state.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["etag"] = etag
        field_dict["id"] = id
        field_dict["labels"] = labels
        field_dict["name"] = name
        field_dict["plugin"] = plugin
        field_dict["state"] = state

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InstancesPageItemsItem.from_dict requires a mapping")
        d = dict(src_dict)
        etag = d.pop("etag")
        if not isinstance(etag, str):
            raise TypeError("Expected a string for etag")

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        labels = InstancesPageItemsItemLabels.from_dict(d.pop("labels"))

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        plugin = _parse_plugin(d.pop("plugin"))

        state = InstancesPageItemsItemState.from_dict(d.pop("state"))

        if cls is InstancesPageItemsItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            instances_page_items_item = cls(
                etag,
                id,
                labels,
                name,
                plugin,
                state,
            )
        else:
            instances_page_items_item = cls(
                etag=etag,
                id=id,
                labels=labels,
                name=name,
                plugin=plugin,
                state=state,
            )

        if d or cls is not InstancesPageItemsItem:
            instances_page_items_item.additional_properties = d
        return instances_page_items_item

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
from ..models.instances_page_items_item_labels import InstancesPageItemsItemLabels
from ..models.instances_page_items_item_plugin_type_0 import InstancesPageItemsItemPluginType0
from ..models.instances_page_items_item_state import InstancesPageItemsItemState
