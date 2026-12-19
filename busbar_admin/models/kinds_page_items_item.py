from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.kinds_page_items_item_display import KindsPageItemsItemDisplay
    from ..models.kinds_page_items_item_record_attributes import KindsPageItemsItemRecordAttributes
    from ..models.kinds_page_items_item_views_item import KindsPageItemsItemViewsItem


T = TypeVar("T", bound="KindsPageItemsItem")


def _parse_grant_field(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for grant_field")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class KindsPageItemsItem:
    """
    Attributes:
        category (str):
        descriptors_uniform (bool):
        display (KindsPageItemsItemDisplay):
        etag (str):
        instance_count (int):
        kind (str):
        record_attributes (KindsPageItemsItemRecordAttributes): JSON Schema of the facts a record of this kind carries
        views (list[KindsPageItemsItemViewsItem]):
        grant_field (None | str | Unset): A plane kind only: the key member that grants it, `allowed_<root term>` (POST
            /keys, role bindings); null when the plane declares no kind a grant can name. Absent on any other kind
        plane (str | Unset): A plane kind only: the plane's registry key as declared, which `kind` folds to the kind
            grammar. Absent on any other kind
        root_term (str | Unset): A plane kind only: the one root config term its image declared (its configuration
            section). Absent on any other kind
        served (bool | Unset): A plane kind only: whether the document writes its root term's section; a linked plane
            whose section is absent is listed but not opened. Absent on any other kind
    """

    category: str

    descriptors_uniform: bool

    display: KindsPageItemsItemDisplay

    etag: str

    instance_count: int

    kind: str

    record_attributes: KindsPageItemsItemRecordAttributes

    views: list[KindsPageItemsItemViewsItem]

    grant_field: None | str | Unset = UNSET

    plane: str | Unset = UNSET

    root_term: str | Unset = UNSET

    served: bool | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.instance_count, int) or isinstance(self.instance_count, bool):
            raise TypeError("Expected an integer for instance_count")
        if self.instance_count < 0:
            raise ValueError("instance_count must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        descriptors_uniform = self.descriptors_uniform

        display = self.display.to_dict()

        etag = self.etag

        if not isinstance(self.instance_count, int) or isinstance(self.instance_count, bool):
            raise TypeError("Expected an integer for instance_count")
        if self.instance_count < 0:
            raise ValueError("instance_count must be >= 0")
        instance_count = self.instance_count

        kind = self.kind

        record_attributes = self.record_attributes.to_dict()

        views = [views_item_data.to_dict() for views_item_data in self.views]

        grant_field: None | str | Unset
        if isinstance(self.grant_field, Unset):
            grant_field = UNSET
        else:
            grant_field = self.grant_field

        plane = self.plane

        root_term = self.root_term

        served = self.served

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["category"] = category
        field_dict["descriptors_uniform"] = descriptors_uniform
        field_dict["display"] = display
        field_dict["etag"] = etag
        field_dict["instance_count"] = instance_count
        field_dict["kind"] = kind
        field_dict["record_attributes"] = record_attributes
        field_dict["views"] = views
        if not isinstance(grant_field, Unset):
            field_dict["grant_field"] = grant_field
        if not isinstance(plane, Unset):
            field_dict["plane"] = plane
        if not isinstance(root_term, Unset):
            field_dict["root_term"] = root_term
        if not isinstance(served, Unset):
            field_dict["served"] = served

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KindsPageItemsItem.from_dict requires a mapping")
        d = dict(src_dict)
        category = d.pop("category")
        if not isinstance(category, str):
            raise TypeError("Expected a string for category")

        descriptors_uniform = d.pop("descriptors_uniform")
        if not isinstance(descriptors_uniform, bool):
            raise TypeError("Expected a boolean for descriptors_uniform")

        display = KindsPageItemsItemDisplay.from_dict(d.pop("display"))

        etag = d.pop("etag")
        if not isinstance(etag, str):
            raise TypeError("Expected a string for etag")

        instance_count = d.pop("instance_count")
        if not isinstance(instance_count, int) or isinstance(instance_count, bool):
            raise TypeError("Expected an integer for instance_count")
        if instance_count < 0:
            raise ValueError("instance_count must be >= 0")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")
        if re.fullmatch("^[a-z][a-z0-9_]{0,31}$", kind) is None:
            raise ValueError("Invalid value for kind")

        record_attributes = KindsPageItemsItemRecordAttributes.from_dict(d.pop("record_attributes"))

        _views = d.pop("views")
        if not isinstance(_views, list):
            raise TypeError("Expected a list for views")
        views = [KindsPageItemsItemViewsItem.from_dict(views_item_data) for views_item_data in _views]

        grant_field = _parse_grant_field(d.pop("grant_field", UNSET))

        plane = d.pop("plane", UNSET)
        if not isinstance(plane, Unset) and (not isinstance(plane, str)):
            raise TypeError("Expected a string for plane")

        root_term = d.pop("root_term", UNSET)
        if not isinstance(root_term, Unset) and (not isinstance(root_term, str)):
            raise TypeError("Expected a string for root_term")

        served = d.pop("served", UNSET)
        if not isinstance(served, Unset) and (not isinstance(served, bool)):
            raise TypeError("Expected a boolean for served")

        if cls is KindsPageItemsItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            kinds_page_items_item = cls(
                category,
                descriptors_uniform,
                display,
                etag,
                instance_count,
                kind,
                record_attributes,
                views,
                grant_field,
                plane,
                root_term,
                served,
            )
        else:
            kinds_page_items_item = cls(
                category=category,
                descriptors_uniform=descriptors_uniform,
                display=display,
                etag=etag,
                instance_count=instance_count,
                kind=kind,
                record_attributes=record_attributes,
                views=views,
                grant_field=grant_field,
                plane=plane,
                root_term=root_term,
                served=served,
            )

        if d or cls is not KindsPageItemsItem:
            kinds_page_items_item.additional_properties = d
        return kinds_page_items_item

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
from ..models.kinds_page_items_item_display import KindsPageItemsItemDisplay
from ..models.kinds_page_items_item_record_attributes import KindsPageItemsItemRecordAttributes
from ..models.kinds_page_items_item_views_item import KindsPageItemsItemViewsItem
