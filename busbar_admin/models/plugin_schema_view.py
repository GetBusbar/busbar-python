from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.plugin_configuration import PluginConfiguration
    from ..models.plugin_trust_view import PluginTrustView


T = TypeVar("T", bound="PluginSchemaView")


def _parse_schema_error(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for schema_error")
    return cast("None | str", data)


def _parse_archive_sha256(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for archive_sha256")
    return cast("None | str | Unset", data)


def _parse_configuration(data: object) -> None | PluginConfiguration | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "root_keys" in data
            and "root_source" in data
            and "declaration_source" in data
            and "declaration_availability" in data
            and "sections" in data
            and "claims" in data
            and "settings_schema_scope" in data
            and "input_schema_complete" in data
            and "configuration_shape" in data
            and "host_policy_paths" in data
        ):
            configuration_type_0 = PluginConfiguration.from_dict(data)

            return configuration_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for configuration") from _last_err
    raise ValueError("Invalid value for configuration")


def _parse_file(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for file")
    return cast("None | str | Unset", data)


def _parse_kind(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for kind")
    return cast("None | str | Unset", data)


def _parse_restart_required_default(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for restart_required_default")
    return cast("bool | None | Unset", data)


def _parse_schema_state(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for schema_state")
    return cast("None | str | Unset", data)


def _parse_version(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for version")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class PluginSchemaView:
    """`GET /plugins/{file}/schema` returns a settings schema from the current registry or a named
    installed archive. It also reports schema errors, trust, and the source of the response.

        Attributes:
            name (str):
            schema (Any): The plugin settings JSON Schema. The canonical Statement takes precedence over the
                legacy manifest field. Null means neither was supplied, or a legacy schema failed parsing
                (with `schema_error`); malformed Statement schemas are refused at admission.
            schema_error (None | str): Set only when the manifest's `settings_schema` was present but failed to parse as
                JSON;
                `null` for a manifest that genuinely never set the field. Never collapsed into a bare
                `schema: null`: a present-but-corrupt schema is a real
                authoring/packaging bug, not "this plugin simply has none."
            source (str): `"statement"` for a linked registry entry, `"manifest"` for a dropped-in registry entry
                or manifest inspection, and `"installed_archive"` for an explicit archive lookup
                bound to the returned archive_sha256. A configured hook uses its module’s registry entry.
            trust (PluginTrustView): Signed admin image trust evidence (ADMIN-API-1.6.r5 §16.3). Signature presence
                is informational; only a satisfying verifier result supplies a fingerprint.
            archive_sha256 (None | str | Unset): Digest of the same complete archive bytes inspected for this schema.
            configuration (None | PluginConfiguration | Unset): Ownership metadata; lifecycle settings schemas do not
                replace authored input grammar.
            file (None | str | Unset): Present for explicit installed_archive lookup; a bare archive filename.
            kind (None | str | Unset): The plugin's `kind` (`hook` | `secret` | …) from its manifest. Both `GET
                /plugins/{file}/schema`
                and `POST /plugins/inspect` emit it (`null` only when the plugin cannot be resolved to a
                manifest). Declared so codegen'd clients keep it.
            restart_required_default (bool | None | Unset): The kind-derived restart-scoping default
                (`busbar_plugin_sign::kind_restart_default`), so
                busbar-ui need not hardcode the kind→default table. Emitted by both schema endpoints (`null`
                only when the plugin has no resolvable manifest/kind). Declared so codegen'd clients keep it.
            schema_state (None | str | Unset): installed_archive lookup: present, absent, or invalid legacy schema.
            version (None | str | Unset): The plugin's semantic version from its manifest. Present on `POST
                /plugins/inspect` (which
                previews an on-disk candidate's manifest) and installed_archive schema reads; absent on
                legacy loaded-registry schema reads. Declared here so a codegen'd client keeps the field the inspect
                handler always sends, rather than silently dropping it.
    """

    name: str

    schema: Any

    schema_error: None | str

    source: str

    trust: PluginTrustView

    archive_sha256: None | str | Unset = UNSET

    configuration: None | PluginConfiguration | Unset = UNSET

    file: None | str | Unset = UNSET

    kind: None | str | Unset = UNSET

    restart_required_default: bool | None | Unset = UNSET

    schema_state: None | str | Unset = UNSET

    version: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        schema_error: None | str
        schema_error = self.schema_error

        source = self.source

        trust = self.trust.to_dict()

        archive_sha256: None | str | Unset
        if isinstance(self.archive_sha256, Unset):
            archive_sha256 = UNSET
        else:
            archive_sha256 = self.archive_sha256

        configuration: dict[str, Any] | None | Unset
        if isinstance(self.configuration, Unset):
            configuration = UNSET
        elif isinstance(self.configuration, PluginConfiguration):
            configuration = self.configuration.to_dict()
        else:
            configuration = self.configuration

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        restart_required_default: bool | None | Unset
        if isinstance(self.restart_required_default, Unset):
            restart_required_default = UNSET
        else:
            restart_required_default = self.restart_required_default

        schema_state: None | str | Unset
        if isinstance(self.schema_state, Unset):
            schema_state = UNSET
        else:
            schema_state = self.schema_state

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["name"] = name
        field_dict["schema"] = schema
        field_dict["schema_error"] = schema_error
        field_dict["source"] = source
        field_dict["trust"] = trust
        if not isinstance(archive_sha256, Unset):
            field_dict["archive_sha256"] = archive_sha256
        if not isinstance(configuration, Unset):
            field_dict["configuration"] = configuration
        if not isinstance(file, Unset):
            field_dict["file"] = file
        if not isinstance(kind, Unset):
            field_dict["kind"] = kind
        if not isinstance(restart_required_default, Unset):
            field_dict["restart_required_default"] = restart_required_default
        if not isinstance(schema_state, Unset):
            field_dict["schema_state"] = schema_state
        if not isinstance(version, Unset):
            field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginSchemaView.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        schema = d.pop("schema")

        schema_error = _parse_schema_error(d.pop("schema_error"))

        source = d.pop("source")
        if not isinstance(source, str):
            raise TypeError("Expected a string for source")

        trust = PluginTrustView.from_dict(d.pop("trust"))

        archive_sha256 = _parse_archive_sha256(d.pop("archive_sha256", UNSET))

        if isinstance(archive_sha256, str) and re.fullmatch("^[0-9a-f]{64}$", archive_sha256) is None:
            raise ValueError("Invalid value for archive_sha256")

        configuration = _parse_configuration(d.pop("configuration", UNSET))

        file = _parse_file(d.pop("file", UNSET))

        kind = _parse_kind(d.pop("kind", UNSET))

        restart_required_default = _parse_restart_required_default(d.pop("restart_required_default", UNSET))

        schema_state = _parse_schema_state(d.pop("schema_state", UNSET))

        version = _parse_version(d.pop("version", UNSET))

        if cls is PluginSchemaView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_schema_view = cls(
                name,
                schema,
                schema_error,
                source,
                trust,
                archive_sha256,
                configuration,
                file,
                kind,
                restart_required_default,
                schema_state,
                version,
            )
        else:
            plugin_schema_view = cls(
                name=name,
                schema=schema,
                schema_error=schema_error,
                source=source,
                trust=trust,
                archive_sha256=archive_sha256,
                configuration=configuration,
                file=file,
                kind=kind,
                restart_required_default=restart_required_default,
                schema_state=schema_state,
                version=version,
            )

        if d or cls is not PluginSchemaView:
            plugin_schema_view.additional_properties = d
        return plugin_schema_view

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
from ..models.plugin_configuration import PluginConfiguration
from ..models.plugin_trust_view import PluginTrustView
