from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_document_mutation_view_configuration import ConfigDocumentMutationViewConfiguration


T = TypeVar("T", bound="ConfigDocumentMutationView")


@_attrs_define(repr=False)
class ConfigDocumentMutationView:
    """
    Attributes:
        applied (bool):
        config_version (int):
        configuration (ConfigDocumentMutationViewConfiguration): Sanitized installed configuration, bound to
            config_version/ETag. Configured values are not an acknowledgement of physical listener, Store, or asynchronous
            plugin activation.
        persisted (bool):
        note (str | Unset):
        reload_to_apply (list[str] | Unset):
    """

    applied: bool

    config_version: int

    configuration: ConfigDocumentMutationViewConfiguration

    persisted: bool

    note: str | Unset = UNSET

    reload_to_apply: list[str] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        applied = self.applied

        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        config_version = self.config_version

        configuration = self.configuration.to_dict()

        persisted = self.persisted

        note = self.note

        reload_to_apply: list[str] | Unset = UNSET
        if not isinstance(self.reload_to_apply, Unset):
            reload_to_apply = self.reload_to_apply

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["applied"] = applied
        field_dict["config_version"] = config_version
        field_dict["configuration"] = configuration
        field_dict["persisted"] = persisted
        if not isinstance(note, Unset):
            field_dict["note"] = note
        if not isinstance(reload_to_apply, Unset):
            field_dict["reload_to_apply"] = reload_to_apply

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigDocumentMutationView.from_dict requires a mapping")
        d = dict(src_dict)
        applied = d.pop("applied")
        if not isinstance(applied, bool):
            raise TypeError("Expected a boolean for applied")

        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        configuration = ConfigDocumentMutationViewConfiguration.from_dict(d.pop("configuration"))

        persisted = d.pop("persisted")
        if not isinstance(persisted, bool):
            raise TypeError("Expected a boolean for persisted")

        note = d.pop("note", UNSET)
        if not isinstance(note, Unset) and (not isinstance(note, str)):
            raise TypeError("Expected a string for note")

        _reload_to_apply = d.pop("reload_to_apply", UNSET)
        reload_to_apply: list[str] | Unset = UNSET
        if _reload_to_apply is not UNSET:
            if not isinstance(_reload_to_apply, list):
                raise TypeError("Expected a list for reload_to_apply")
            if not all(isinstance(item, str) for item in _reload_to_apply):
                raise TypeError("Invalid list element for reload_to_apply")
            reload_to_apply = cast("list[str]", _reload_to_apply)

        if cls is ConfigDocumentMutationView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_document_mutation_view = cls(
                applied,
                config_version,
                configuration,
                persisted,
                note,
                reload_to_apply,
            )
        else:
            config_document_mutation_view = cls(
                applied=applied,
                config_version=config_version,
                configuration=configuration,
                persisted=persisted,
                note=note,
                reload_to_apply=reload_to_apply,
            )

        if d or cls is not ConfigDocumentMutationView:
            config_document_mutation_view.additional_properties = d
        return config_document_mutation_view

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
from ..models.config_document_mutation_view_configuration import ConfigDocumentMutationViewConfiguration
