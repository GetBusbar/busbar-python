from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_tree_view_digest_sections import ConfigTreeViewDigestSections


T = TypeVar("T", bound="ConfigTreeViewDigest")


@_attrs_define(repr=False)
class ConfigTreeViewDigest:
    """AR-20: sha256 over the projected document and each projected section

    Attributes:
        document (str | Unset):
        sections (ConfigTreeViewDigestSections | Unset):
    """

    document: str | Unset = UNSET

    sections: ConfigTreeViewDigestSections | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document = self.document

        sections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = self.sections.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        if not isinstance(document, Unset):
            field_dict["document"] = document
        if not isinstance(sections, Unset):
            field_dict["sections"] = sections

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigTreeViewDigest.from_dict requires a mapping")
        d = dict(src_dict)
        document = d.pop("document", UNSET)
        if not isinstance(document, Unset) and (not isinstance(document, str)):
            raise TypeError("Expected a string for document")
        if isinstance(document, str) and re.fullmatch("^sha256:[0-9a-f]{64}$", document) is None:
            raise ValueError("Invalid value for document")

        _sections = d.pop("sections", UNSET)
        sections: ConfigTreeViewDigestSections | Unset
        if isinstance(_sections, Unset):
            sections = UNSET
        else:
            sections = ConfigTreeViewDigestSections.from_dict(_sections)

        if cls is ConfigTreeViewDigest:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_tree_view_digest = cls(
                document,
                sections,
            )
        else:
            config_tree_view_digest = cls(
                document=document,
                sections=sections,
            )

        if d or cls is not ConfigTreeViewDigest:
            config_tree_view_digest.additional_properties = d
        return config_tree_view_digest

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
from ..models.config_tree_view_digest_sections import ConfigTreeViewDigestSections
