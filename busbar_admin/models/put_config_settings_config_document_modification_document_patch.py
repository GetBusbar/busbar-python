from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset, _check_set_remove_overlap, to_standard_json

if TYPE_CHECKING:
    from ..models.put_config_settings_config_document_modification_document_patch_set import (
        PutConfigSettingsConfigDocumentModificationDocumentPatchSet,
    )


T = TypeVar("T", bound="PutConfigSettingsConfigDocumentModificationDocumentPatch")


@_attrs_define(repr=False)
class PutConfigSettingsConfigDocumentModificationDocumentPatch:
    """Lowest-priority Store overlay over config.yaml, parsed with boot's schema. RFC6901 paths; strict sequence indices
    replace existing entries, terminal - appends. Within one request, indices name the input snapshot; sets precede
    descending removals. Each subsequent request addresses the current authored document. Null is a value, removal is
    explicit. Omitted values including secrets survive. Overlapping paths and edits shadowed by existing typed overlays
    are refused. Restart-only fields are reported. Patch history is bounded to 4096 total operations and 1 MiB; pointer
    depth is at most 128. Limit violations reject the transaction.

        Attributes:
            remove (list[str] | Unset):
            set_ (PutConfigSettingsConfigDocumentModificationDocumentPatchSet | Unset):
    """

    remove: list[str] | Unset = UNSET

    set_: PutConfigSettingsConfigDocumentModificationDocumentPatchSet | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        _check_set_remove_overlap(self.set_, self.remove, json_pointers=True)

    def to_dict(self) -> dict[str, Any]:
        remove: list[str] | Unset = UNSET
        if not isinstance(self.remove, Unset):
            remove = self.remove

        set_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.set_, Unset):
            set_ = self.set_.to_dict()

        _check_set_remove_overlap(set_, remove, json_pointers=True)

        field_dict: dict[str, Any] = {}
        if not isinstance(remove, Unset):
            field_dict["remove"] = remove
        if not isinstance(set_, Unset):
            field_dict["set"] = set_

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutConfigSettingsConfigDocumentModificationDocumentPatch.from_dict requires a mapping")
        d = dict(src_dict)
        _remove = d.pop("remove", UNSET)
        remove: list[str] | Unset = UNSET
        if _remove is not UNSET:
            if not isinstance(_remove, list):
                raise TypeError("Expected a list for remove")
            if not all(isinstance(item, str) for item in _remove):
                raise TypeError("Invalid list element for remove")
            remove = cast("list[str]", _remove)

        _set_ = d.pop("set", UNSET)
        set_: PutConfigSettingsConfigDocumentModificationDocumentPatchSet | Unset
        if isinstance(_set_, Unset):
            set_ = UNSET
        else:
            set_ = PutConfigSettingsConfigDocumentModificationDocumentPatchSet.from_dict(_set_)

        _check_set_remove_overlap(set_, remove, json_pointers=True)
        if d:
            raise ValueError("Unexpected fields for PutConfigSettingsConfigDocumentModificationDocumentPatch")
        if cls is PutConfigSettingsConfigDocumentModificationDocumentPatch:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            put_config_settings_config_document_modification_document_patch = cls(
                remove,
                set_,
            )
        else:
            put_config_settings_config_document_modification_document_patch = cls(
                remove=remove,
                set_=set_,
            )

        return put_config_settings_config_document_modification_document_patch


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_config_document_modification_document_patch_set import (
    PutConfigSettingsConfigDocumentModificationDocumentPatchSet,
)
