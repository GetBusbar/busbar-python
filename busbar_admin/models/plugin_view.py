from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.plugin_configuration import PluginConfiguration
    from ..models.plugin_fips_view import PluginFipsView
    from ..models.plugin_trust_view import PluginTrustView


T = TypeVar("T", bound="PluginView")


def _parse_active(data: object) -> bool | None:
    if data is None:
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for active")
    return cast("bool | None", data)


def _parse_target(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for target")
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


def _parse_error(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for error")
    return cast("None | str | Unset", data)


def _parse_file(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for file")
    return cast("None | str | Unset", data)


def _parse_fips(data: object) -> None | PluginFipsView | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "status" in data and "compliant" in data:
            fips_type_0 = PluginFipsView.from_dict(data)

            return fips_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for fips") from _last_err
    raise ValueError("Invalid value for fips")


def _parse_interface_version(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for interface_version")
    return cast("int | None | Unset", data)


def _parse_publisher(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for publisher")
    return cast("None | str | Unset", data)


def _parse_schema_error(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for schema_error")
    return cast("None | str | Unset", data)


def _parse_schema_url(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for schema_url")
    return cast("None | str | Unset", data)


def _parse_trust(data: object) -> None | PluginTrustView | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "signature_present" in data
            and "key_fingerprint" in data
            and "verdict" in data
            and "keys_doc_version" in data
        ):
            trust_type_0 = PluginTrustView.from_dict(data)

            return trust_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for trust") from _last_err
    raise ValueError("Invalid value for trust")


def _parse_valid(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for valid")
    return cast("bool | None | Unset", data)


def _parse_version(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for version")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class PluginView:
    """One plugin in the plugin catalog (`GET /api/v1/admin/plugins?type=`). A plugin is either
    COMPILED-IN (baked into the binary, feature-gated, provably removable via `--no-default-features`)
    or a signed DYNAMIC-LIBRARY plugin (a loadable `.so`/`.dll`/`.dylib`, dlopen'd over the signed
    plugin ABI; this covers `auth`, `hooks`, and `store` plugin kinds alike as of 1.5.0; the
    retired 1.4.x socket/webhook "external" transport is gone). `active` is `Some(true/false)`
    where activation is tracked (auth modules: in the chain?; hook plugins: configured = true;
    dynamic store: the configured `store.module`) and `None` where it is a per-member-group concern not
    summarized here (compiled-in routing policies). Additive-only.

        Attributes:
            active (bool | None): Whether the plugin is currently active, where tracked; `None` when activation is not
                summarized
                at this level.
            has_schema (bool): Whether the plugin publishes a schema at `schema_url`. The canonical Statement schema
                takes precedence over the legacy manifest field. Linked plugins can publish schemas too.
                Malformed legacy schema text reports `schema_error`; an unreadable installed archive
                instead reports unavailable and cannot publish a verifiable URL.
            loader (str): `"compiled-in"` or `"plugin"` (a dlopen'd dynamic-library plugin: auth, hook, and store
                kinds alike as of 1.5.0's signed plugin ABI). The operator credential's auth row reads
                `"installed"`: it is an admitted plugin row, linked or dropped, never a built-in.
            name (str):
            target (None | str): For a dynamic-library plugin, its NAME (not a socket path or URL, the retired 1.4.x
                transport target). `None` for compiled-in.
            type_ (str): Plugin kind: `auth`, `hooks`/`hook`, `store`, `secret`, `export`, `plane`, or `transport`.
            archive_sha256 (None | str | Unset): SHA-256 of the complete on-disk archive bytes, not the library inside it.
                Absent for rows without a readable backing archive. Use as an optional mutation preimage.
            configuration (None | PluginConfiguration | Unset): Configuration ownership and declaration availability; no
                plugin settings values.
            error (None | str | Unset): Why a dynamic-library plugin did not validate (`valid: false`): a short, secret-free
                reason.
            file (None | str | Unset): The artifact FILENAME in `plugins.dir`: the `{file}` path segment `DELETE
                /plugins/{file}` and `GET /plugins/{file}/schema` key off (a list row previously
                carried no field a client could feed straight back into either sibling endpoint; `target`
                is documented as the manifest NAME, not necessarily the on-disk filename, and is not a
                reliable substitute). `None` for compiled-in/external rows, which have no backing artifact
                to name. Additive; existing consumers reading only the pre-1.5.1 fields are unaffected.
            fips (None | PluginFipsView | Unset): FIPS compliance classification under a FIPS crypto backend (`None` on non-
                FIPS builds).
            interface_version (int | None | Unset): The store C-ABI (`interface_version`) the manifest declares (dynamic-
                library plugins with a
                manifest). Operator-facing name for the "ABI" the engine speaks.
            publisher (None | str | Unset): The manifest's declared publisher (dynamic-library plugins with a manifest).
            schema_error (None | str | Unset): A malformed legacy schema, or an unavailable installed-archive schema.
                Distinct from
                an absent schema. Malformed legacy schema text keeps its URL; an unreadable archive
                omits the URL because the engine cannot bind a schema lookup to its bytes.
            schema_url (None | str | Unset): Relative schema URL under the admin origin. Artifact URLs include
                source=installed_archive
                and expected_archive_sha256 to inspect the exact disk bytes, not an older loaded generation.
                A malformed legacy schema keeps a URL and reports schema_error. Absent when no schema
                is published, or the archive cannot be read within the admission cap (an unavailable error).
                Linked rows use their registered name in the current registry and need no backing file.
            trust (None | PluginTrustView | Unset): Image trust evidence for the represented generation; declared publisher
                names are not proof.
            valid (bool | None | Unset): For a dynamic-library plugin: whether the library validated as a busbar store
                plugin the engine
                can load (ABI handshake). `None` for compiled-in/external.
            version (None | str | Unset): The registered plugin version, or the signed manifest version for a dropped-in
                artifact.
    """

    active: bool | None

    has_schema: bool

    loader: str

    name: str

    target: None | str

    type_: str

    archive_sha256: None | str | Unset = UNSET

    configuration: None | PluginConfiguration | Unset = UNSET

    error: None | str | Unset = UNSET

    file: None | str | Unset = UNSET

    fips: None | PluginFipsView | Unset = UNSET

    interface_version: int | None | Unset = UNSET

    publisher: None | str | Unset = UNSET

    schema_error: None | str | Unset = UNSET

    schema_url: None | str | Unset = UNSET

    trust: None | PluginTrustView | Unset = UNSET

    valid: bool | None | Unset = UNSET

    version: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.interface_version, Unset) and self.interface_version is not None:
            if not isinstance(self.interface_version, int) or isinstance(self.interface_version, bool):
                raise TypeError("Expected an integer for interface_version")
            if self.interface_version < 0:
                raise ValueError("interface_version must be >= 0")
            if self.interface_version > 4294967295:
                raise ValueError("interface_version must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        active: bool | None
        active = self.active

        has_schema = self.has_schema

        loader = self.loader

        name = self.name

        target: None | str
        target = self.target

        type_ = self.type_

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

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        file: None | str | Unset
        if isinstance(self.file, Unset):
            file = UNSET
        else:
            file = self.file

        fips: dict[str, Any] | None | Unset
        if isinstance(self.fips, Unset):
            fips = UNSET
        elif isinstance(self.fips, PluginFipsView):
            fips = self.fips.to_dict()
        else:
            fips = self.fips

        if not isinstance(self.interface_version, Unset) and self.interface_version is not None:
            if not isinstance(self.interface_version, int) or isinstance(self.interface_version, bool):
                raise TypeError("Expected an integer for interface_version")
            if self.interface_version < 0:
                raise ValueError("interface_version must be >= 0")
            if self.interface_version > 4294967295:
                raise ValueError("interface_version must be <= 4294967295")
        interface_version: int | None | Unset
        if isinstance(self.interface_version, Unset):
            interface_version = UNSET
        else:
            interface_version = self.interface_version

        publisher: None | str | Unset
        if isinstance(self.publisher, Unset):
            publisher = UNSET
        else:
            publisher = self.publisher

        schema_error: None | str | Unset
        if isinstance(self.schema_error, Unset):
            schema_error = UNSET
        else:
            schema_error = self.schema_error

        schema_url: None | str | Unset
        if isinstance(self.schema_url, Unset):
            schema_url = UNSET
        else:
            schema_url = self.schema_url

        trust: dict[str, Any] | None | Unset
        if isinstance(self.trust, Unset):
            trust = UNSET
        elif isinstance(self.trust, PluginTrustView):
            trust = self.trust.to_dict()
        else:
            trust = self.trust

        valid: bool | None | Unset
        if isinstance(self.valid, Unset):
            valid = UNSET
        else:
            valid = self.valid

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["active"] = active
        field_dict["has_schema"] = has_schema
        field_dict["loader"] = loader
        field_dict["name"] = name
        field_dict["target"] = target
        field_dict["type"] = type_
        if not isinstance(archive_sha256, Unset):
            field_dict["archive_sha256"] = archive_sha256
        if not isinstance(configuration, Unset):
            field_dict["configuration"] = configuration
        if not isinstance(error, Unset):
            field_dict["error"] = error
        if not isinstance(file, Unset):
            field_dict["file"] = file
        if not isinstance(fips, Unset):
            field_dict["fips"] = fips
        if not isinstance(interface_version, Unset):
            field_dict["interface_version"] = interface_version
        if not isinstance(publisher, Unset):
            field_dict["publisher"] = publisher
        if not isinstance(schema_error, Unset):
            field_dict["schema_error"] = schema_error
        if not isinstance(schema_url, Unset):
            field_dict["schema_url"] = schema_url
        if not isinstance(trust, Unset):
            field_dict["trust"] = trust
        if not isinstance(valid, Unset):
            field_dict["valid"] = valid
        if not isinstance(version, Unset):
            field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginView.from_dict requires a mapping")
        d = dict(src_dict)

        active = _parse_active(d.pop("active"))

        has_schema = d.pop("has_schema")
        if not isinstance(has_schema, bool):
            raise TypeError("Expected a boolean for has_schema")

        loader = d.pop("loader")
        if not isinstance(loader, str):
            raise TypeError("Expected a string for loader")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        target = _parse_target(d.pop("target"))

        type_ = d.pop("type")
        if not isinstance(type_, str):
            raise TypeError("Expected a string for type")

        archive_sha256 = _parse_archive_sha256(d.pop("archive_sha256", UNSET))

        if isinstance(archive_sha256, str) and re.fullmatch("^[0-9a-f]{64}$", archive_sha256) is None:
            raise ValueError("Invalid value for archive_sha256")

        configuration = _parse_configuration(d.pop("configuration", UNSET))

        error = _parse_error(d.pop("error", UNSET))

        file = _parse_file(d.pop("file", UNSET))

        fips = _parse_fips(d.pop("fips", UNSET))

        interface_version = _parse_interface_version(d.pop("interface_version", UNSET))

        if not isinstance(interface_version, Unset) and interface_version is not None:
            if not isinstance(interface_version, int) or isinstance(interface_version, bool):
                raise TypeError("Expected an integer for interface_version")
            if interface_version < 0:
                raise ValueError("interface_version must be >= 0")
            if interface_version > 4294967295:
                raise ValueError("interface_version must be <= 4294967295")

        publisher = _parse_publisher(d.pop("publisher", UNSET))

        schema_error = _parse_schema_error(d.pop("schema_error", UNSET))

        schema_url = _parse_schema_url(d.pop("schema_url", UNSET))

        trust = _parse_trust(d.pop("trust", UNSET))

        valid = _parse_valid(d.pop("valid", UNSET))

        version = _parse_version(d.pop("version", UNSET))

        if cls is PluginView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_view = cls(
                active,
                has_schema,
                loader,
                name,
                target,
                type_,
                archive_sha256,
                configuration,
                error,
                file,
                fips,
                interface_version,
                publisher,
                schema_error,
                schema_url,
                trust,
                valid,
                version,
            )
        else:
            plugin_view = cls(
                active=active,
                has_schema=has_schema,
                loader=loader,
                name=name,
                target=target,
                type_=type_,
                archive_sha256=archive_sha256,
                configuration=configuration,
                error=error,
                file=file,
                fips=fips,
                interface_version=interface_version,
                publisher=publisher,
                schema_error=schema_error,
                schema_url=schema_url,
                trust=trust,
                valid=valid,
                version=version,
            )

        if d or cls is not PluginView:
            plugin_view.additional_properties = d
        return plugin_view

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
from ..models.plugin_fips_view import PluginFipsView
from ..models.plugin_trust_view import PluginTrustView
