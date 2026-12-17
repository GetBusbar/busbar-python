from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.plugin_configuration_section import PluginConfigurationSection


T = TypeVar("T", bound="PluginConfiguration")


@_attrs_define(repr=False)
class PluginConfiguration:
    """Configuration ownership, not a replacement for the declaring parser's input grammar.

    Attributes:
        claims (list[str]): Transport URL schemes from the Statement; empty is never inferred from a module name.
        configuration_shape (str): Transport uses provider_catalog_and_deployment; other kinds use kind_root or
            declared_sections.
        declaration_availability (str): present, absent (legacy/no Statement), or unavailable
            (unreadable/refused/unresolved).
        declaration_source (str): linked_statement, loaded_manifest, installed_archive, manifest, or unavailable.
        host_policy_paths (list[str]): Existing host inputs to TransportSettings, not arbitrary per-transport settings.
        input_schema_complete (bool): False: the lifecycle schema alone is not the complete authored configuration
            grammar.
        root_keys (list[str]): Kind::verb for non-planes; the declaring and other non-consumed Statement sections for
            planes.
        root_source (str): kind_verb, statement, or unavailable. A missing declaration never guesses a plane root.
        sections (list[PluginConfigurationSection]): Statement sections, including consumed sections which are not owned
            config roots.
        settings_schema_scope (str): Lifecycle settings only. Host-reserved fields and SecretRef transformations still
            apply.
    """

    claims: list[str]

    configuration_shape: str

    declaration_availability: str

    declaration_source: str

    host_policy_paths: list[str]

    input_schema_complete: bool

    root_keys: list[str]

    root_source: str

    sections: list[PluginConfigurationSection]

    settings_schema_scope: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        claims = self.claims

        configuration_shape = self.configuration_shape

        declaration_availability = self.declaration_availability

        declaration_source = self.declaration_source

        host_policy_paths = self.host_policy_paths

        input_schema_complete = self.input_schema_complete

        root_keys = self.root_keys

        root_source = self.root_source

        sections = [sections_item_data.to_dict() for sections_item_data in self.sections]

        settings_schema_scope = self.settings_schema_scope

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["claims"] = claims
        field_dict["configuration_shape"] = configuration_shape
        field_dict["declaration_availability"] = declaration_availability
        field_dict["declaration_source"] = declaration_source
        field_dict["host_policy_paths"] = host_policy_paths
        field_dict["input_schema_complete"] = input_schema_complete
        field_dict["root_keys"] = root_keys
        field_dict["root_source"] = root_source
        field_dict["sections"] = sections
        field_dict["settings_schema_scope"] = settings_schema_scope

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginConfiguration.from_dict requires a mapping")
        d = dict(src_dict)
        _claims = d.pop("claims")
        if not isinstance(_claims, list):
            raise TypeError("Expected a list for claims")
        if not all(isinstance(item, str) for item in _claims):
            raise TypeError("Invalid list element for claims")
        claims = cast("list[str]", _claims)

        configuration_shape = d.pop("configuration_shape")
        if not isinstance(configuration_shape, str):
            raise TypeError("Expected a string for configuration_shape")

        declaration_availability = d.pop("declaration_availability")
        if not isinstance(declaration_availability, str):
            raise TypeError("Expected a string for declaration_availability")

        declaration_source = d.pop("declaration_source")
        if not isinstance(declaration_source, str):
            raise TypeError("Expected a string for declaration_source")

        _host_policy_paths = d.pop("host_policy_paths")
        if not isinstance(_host_policy_paths, list):
            raise TypeError("Expected a list for host_policy_paths")
        if not all(isinstance(item, str) for item in _host_policy_paths):
            raise TypeError("Invalid list element for host_policy_paths")
        host_policy_paths = cast("list[str]", _host_policy_paths)

        input_schema_complete = d.pop("input_schema_complete")
        if not isinstance(input_schema_complete, bool):
            raise TypeError("Expected a boolean for input_schema_complete")

        _root_keys = d.pop("root_keys")
        if not isinstance(_root_keys, list):
            raise TypeError("Expected a list for root_keys")
        if not all(isinstance(item, str) for item in _root_keys):
            raise TypeError("Invalid list element for root_keys")
        root_keys = cast("list[str]", _root_keys)

        root_source = d.pop("root_source")
        if not isinstance(root_source, str):
            raise TypeError("Expected a string for root_source")

        _sections = d.pop("sections")
        if not isinstance(_sections, list):
            raise TypeError("Expected a list for sections")
        sections = [PluginConfigurationSection.from_dict(sections_item_data) for sections_item_data in _sections]

        settings_schema_scope = d.pop("settings_schema_scope")
        if not isinstance(settings_schema_scope, str):
            raise TypeError("Expected a string for settings_schema_scope")

        if cls is PluginConfiguration:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_configuration = cls(
                claims,
                configuration_shape,
                declaration_availability,
                declaration_source,
                host_policy_paths,
                input_schema_complete,
                root_keys,
                root_source,
                sections,
                settings_schema_scope,
            )
        else:
            plugin_configuration = cls(
                claims=claims,
                configuration_shape=configuration_shape,
                declaration_availability=declaration_availability,
                declaration_source=declaration_source,
                host_policy_paths=host_policy_paths,
                input_schema_complete=input_schema_complete,
                root_keys=root_keys,
                root_source=root_source,
                sections=sections,
                settings_schema_scope=settings_schema_scope,
            )

        if d or cls is not PluginConfiguration:
            plugin_configuration.additional_properties = d
        return plugin_configuration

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
from ..models.plugin_configuration_section import PluginConfigurationSection
