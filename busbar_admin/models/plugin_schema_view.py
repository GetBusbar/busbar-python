from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plugin_configuration import PluginConfiguration


T = TypeVar("T", bound="PluginSchemaView")


def _parse_configuration(data: object) -> None | PluginConfiguration | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    try:
        if isinstance(data, dict):
            configuration_type_0 = PluginConfiguration.from_dict(data)

            return configuration_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    raise ValueError("Invalid value for configuration")


@_attrs_define(repr=False)
class PluginSchemaView:
    """`GET /plugins/{name}/schema`: the generalized, all-kinds sibling of [`HookSchemaView`].
    Carries `trust`/`source`/`schema_error` on top of
    `{name, schema}` so busbar-ui never has to infer trust state or the describe/manifest
    precedence rule from context; the server always picks exactly one source and reports which.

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
            trust (str): `"trusted" | "unverified" | "rejected"`: the same vocabulary the plugin catalog already
                uses (never `"verified"`).
            source (str): `"describe"` when a currently-loaded `kind: hook` answered its live `describe` wire
                message; `"statement"` for a linked plugin; `"manifest"` for a dropped-in plugin
                (its signed Statement schema, or the legacy manifest fallback); "installed_archive" for
                an explicit archive lookup bound to the returned archive_sha256. source=linked_statement
                requests read the startup cache and return "statement" here. Lets
                busbar-ui explain "why does this form look different from what I expected" without
                implementing the describe/manifest precedence rule itself.
            configuration (None | PluginConfiguration | Unset): Ownership metadata; lifecycle settings schemas do not
                replace authored input grammar.
            version (None | str | Unset): The plugin's semantic version from its manifest. Present on `POST
                /plugins/inspect` (which
                previews an on-disk candidate's manifest) and installed_archive schema reads; absent on
                legacy loaded-registry schema reads. Declared here so a codegen'd client keeps the field the inspect
                handler always sends, rather than silently dropping it.
            file (None | str | Unset): Present for explicit installed_archive lookup; a bare archive filename.
            archive_sha256 (None | str | Unset): Digest of the same complete archive bytes inspected for this schema.
            schema_state (None | str | Unset): installed_archive lookup: present, absent, or invalid legacy schema.
            kind (None | str | Unset): The plugin's `kind` (`hook` | `secret` | …) from its manifest. Both `GET
                /plugins/{file}/schema`
                and `POST /plugins/inspect` emit it (`null` only when the plugin cannot be resolved to a
                manifest). Declared so codegen'd clients keep it.
            restart_required_default (bool | None | Unset): The kind-derived restart-scoping default
                (`busbar_plugin_sign::kind_restart_default`), so
                busbar-ui need not hardcode the kind→default table. Emitted by both schema endpoints (`null`
                only when the plugin has no resolvable manifest/kind). Declared so codegen'd clients keep it.
    """

    name: str

    schema: Any

    schema_error: None | str

    trust: str

    source: str

    configuration: None | PluginConfiguration | Unset = UNSET

    version: None | str | Unset = UNSET

    file: None | str | Unset = UNSET

    archive_sha256: None | str | Unset = UNSET

    schema_state: None | str | Unset = UNSET

    kind: None | str | Unset = UNSET

    restart_required_default: bool | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema = self.schema

        schema_error: None | str
        schema_error = self.schema_error

        trust = self.trust

        source = self.source

        configuration: dict[str, Any] | None | Unset
        if isinstance(self.configuration, Unset):
            configuration = UNSET
        elif isinstance(self.configuration, PluginConfiguration):
            configuration = self.configuration.to_dict()
        else:
            configuration = self.configuration

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        archive_sha256: None | str | Unset
        if isinstance(self.archive_sha256, Unset):
            archive_sha256 = UNSET
        else:
            archive_sha256 = self.archive_sha256

        schema_state: None | str | Unset
        if isinstance(self.schema_state, Unset):
            schema_state = UNSET
        else:
            schema_state = self.schema_state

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

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["name"] = name
        field_dict["schema"] = schema
        field_dict["schema_error"] = schema_error
        field_dict["trust"] = trust
        field_dict["source"] = source
        if not isinstance(configuration, Unset):
            field_dict["configuration"] = configuration
        if not isinstance(version, Unset):
            field_dict["version"] = version
        if not isinstance(file, Unset):
            field_dict["file"] = file
        if not isinstance(archive_sha256, Unset):
            field_dict["archive_sha256"] = archive_sha256
        if not isinstance(schema_state, Unset):
            field_dict["schema_state"] = schema_state
        if not isinstance(kind, Unset):
            field_dict["kind"] = kind
        if not isinstance(restart_required_default, Unset):
            field_dict["restart_required_default"] = restart_required_default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginSchemaView.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")

        schema = d.pop("schema")

        schema_error = cast("None | str", d.pop("schema_error"))

        trust = d.pop("trust")

        source = d.pop("source")

        configuration = _parse_configuration(d.pop("configuration", UNSET))

        version = cast("None | str | Unset", d.pop("version", UNSET))

        file = cast("None | str | Unset", d.pop("file", UNSET))

        archive_sha256 = cast("None | str | Unset", d.pop("archive_sha256", UNSET))

        schema_state = cast("None | str | Unset", d.pop("schema_state", UNSET))

        kind = cast("None | str | Unset", d.pop("kind", UNSET))

        restart_required_default = cast("bool | None | Unset", d.pop("restart_required_default", UNSET))

        if cls is PluginSchemaView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_schema_view = cls(
                name,
                schema,
                schema_error,
                trust,
                source,
                configuration,
                version,
                file,
                archive_sha256,
                schema_state,
                kind,
                restart_required_default,
            )
        else:
            plugin_schema_view = cls(
                name=name,
                schema=schema,
                schema_error=schema_error,
                trust=trust,
                source=source,
                configuration=configuration,
                version=version,
                file=file,
                archive_sha256=archive_sha256,
                schema_state=schema_state,
                kind=kind,
                restart_required_default=restart_required_default,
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
