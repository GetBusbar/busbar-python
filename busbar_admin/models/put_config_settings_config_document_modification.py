from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.put_config_settings_config_document_modification_document_patch import (
        PutConfigSettingsConfigDocumentModificationDocumentPatch,
    )
    from ..models.put_config_settings_config_document_modification_providers_patch import (
        PutConfigSettingsConfigDocumentModificationProvidersPatch,
    )


T = TypeVar("T", bound="PutConfigSettingsConfigDocumentModification")


@_attrs_define(repr=False)
class PutConfigSettingsConfigDocumentModification:
    """
    Attributes:
        document_patch (PutConfigSettingsConfigDocumentModificationDocumentPatch): Lowest-priority Store overlay over
            config.yaml, parsed with boot's schema. RFC6901 paths; strict sequence indices replace existing entries,
            terminal - appends. Within one request, indices name the input snapshot; sets precede descending removals. Each
            subsequent request addresses the current authored document. Null is a value, removal is explicit. Omitted values
            including secrets survive. Overlapping paths and edits shadowed by existing typed overlays are refused. Restart-
            only fields are reported. Patch history is bounded to 4096 total operations and 1 MiB; pointer depth is at most
            128. Limit violations reject the transaction.
        providers_patch (PutConfigSettingsConfigDocumentModificationProvidersPatch | Unset): Edits providers.yaml
            through its boot grammar in the same Store transaction. Paths start with catalog entry names. Deployment
            overrides that shadow an edit are refused.
        reset_document_paths (list[str] | Unset): Forget only these exact prior document edits before merging the new
            edit; typed overlays are never removed.
        reset_providers_paths (list[str] | Unset): Forget only these exact prior catalog edits before merging
            providers_patch.
    """

    document_patch: PutConfigSettingsConfigDocumentModificationDocumentPatch

    providers_patch: PutConfigSettingsConfigDocumentModificationProvidersPatch | Unset = UNSET

    reset_document_paths: list[str] | Unset = UNSET

    reset_providers_paths: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        document_patch = self.document_patch.to_dict()

        providers_patch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.providers_patch, Unset):
            providers_patch = self.providers_patch.to_dict()

        reset_document_paths: list[str] | Unset = UNSET
        if not isinstance(self.reset_document_paths, Unset):
            reset_document_paths = self.reset_document_paths

        reset_providers_paths: list[str] | Unset = UNSET
        if not isinstance(self.reset_providers_paths, Unset):
            reset_providers_paths = self.reset_providers_paths

        field_dict: dict[str, Any] = {
            "document_patch": document_patch,
        }
        if not isinstance(providers_patch, Unset):
            field_dict["providers_patch"] = providers_patch
        if not isinstance(reset_document_paths, Unset):
            field_dict["reset_document_paths"] = reset_document_paths
        if not isinstance(reset_providers_paths, Unset):
            field_dict["reset_providers_paths"] = reset_providers_paths

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutConfigSettingsConfigDocumentModification.from_dict requires a mapping")
        d = dict(src_dict)
        document_patch = PutConfigSettingsConfigDocumentModificationDocumentPatch.from_dict(d.pop("document_patch"))

        _providers_patch = d.pop("providers_patch", UNSET)
        providers_patch: PutConfigSettingsConfigDocumentModificationProvidersPatch | Unset
        if isinstance(_providers_patch, Unset):
            providers_patch = UNSET
        else:
            providers_patch = PutConfigSettingsConfigDocumentModificationProvidersPatch.from_dict(_providers_patch)

        _reset_document_paths = d.pop("reset_document_paths", UNSET)
        reset_document_paths: list[str] | Unset = UNSET
        if _reset_document_paths is not UNSET:
            if not isinstance(_reset_document_paths, list):
                raise TypeError("Expected a list for reset_document_paths")
            if not all(isinstance(item, str) for item in _reset_document_paths):
                raise TypeError("Invalid list element for reset_document_paths")
            reset_document_paths = cast("list[str]", _reset_document_paths)

        _reset_providers_paths = d.pop("reset_providers_paths", UNSET)
        reset_providers_paths: list[str] | Unset = UNSET
        if _reset_providers_paths is not UNSET:
            if not isinstance(_reset_providers_paths, list):
                raise TypeError("Expected a list for reset_providers_paths")
            if not all(isinstance(item, str) for item in _reset_providers_paths):
                raise TypeError("Invalid list element for reset_providers_paths")
            reset_providers_paths = cast("list[str]", _reset_providers_paths)

        if d:
            raise ValueError("Unexpected fields for PutConfigSettingsConfigDocumentModification")
        if cls is PutConfigSettingsConfigDocumentModification:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            put_config_settings_config_document_modification = cls(
                document_patch,
                providers_patch,
                reset_document_paths,
                reset_providers_paths,
            )
        else:
            put_config_settings_config_document_modification = cls(
                document_patch=document_patch,
                providers_patch=providers_patch,
                reset_document_paths=reset_document_paths,
                reset_providers_paths=reset_providers_paths,
            )

        return put_config_settings_config_document_modification


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_config_document_modification_document_patch import (
    PutConfigSettingsConfigDocumentModificationDocumentPatch,
)
from ..models.put_config_settings_config_document_modification_providers_patch import (
    PutConfigSettingsConfigDocumentModificationProvidersPatch,
)
