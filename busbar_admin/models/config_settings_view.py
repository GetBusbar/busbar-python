from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_settings_view_configuration import ConfigSettingsViewConfiguration


T = TypeVar("T", bound="ConfigSettingsView")


def _parse_desired_revision(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for desired_revision")
    return cast("None | str | Unset", data)


def _parse_note(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for note")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class ConfigSettingsView:
    """`GET`/`PUT /config/settings` (1.5.0 full-config coverage): the API-settable single-value config
    overlay (`root` section) and, on a PUT, the apply metadata. `settings` is the CURRENT effective
    root override (the merge of prior overlay + this request). It is overlay-persisted so it survives
    a restart. 1.5.3: a MUTABLE config always has a writable `config.overlay` backend (the boot
    invariant), so a successful PUT is ALWAYS durable; a LOCKED config (`config.locked: true`) refuses
    the PUT (`400`) instead of applying it in memory only; the silent-loss outcome is gone.
    `reload_to_apply` names the fields whose new value is DURABLY STORED but not yet LIVE: the
    process-level binds (`listen`/`admin_listen` socket, `tls`/`admin_tls` bind, and the
    `admin_require_mtls` boot-guard) are read once at process start, and the durable `store` backend
    is reused across a hot reload; none can hot-swap, so they take effect on the next RESTART (or a
    supervisor restart), NEVER on a
    `POST /config/reload`: a reload re-reads disk and rebuilds the `App` but does not rebind sockets,
    rebuild the TLS acceptor, or re-open the store. It is always EMPTY when nothing was durably stored
    (no overlay); `note` names the affected fields instead. Everything else
    (`security`/`health`/`routing`) is LIVE on the swap;
    `limits` is live EXCEPT four boot-scoped fields (see `reload_to_apply_fields`):
    `upstream_request_timeout_secs` and the two upstream connection-reuse idle fields, which the
    reused `UpstreamClients` only reads once at boot, and `max_inbound_concurrent`, which is baked
    once into the data router's `GlobalConcurrencyLimitLayer` at process start (a config apply swaps
    only `Arc<App>`, never the router): two independent freezing mechanisms.
    There is NO
    `observability` section here, and no `metrics` one either: 1.5.3 DELETED both from the config
    grammar, and `RootSettings` (what this endpoint projects) carries neither field: a PUT naming
    `observability` is a loud `400` (`deny_unknown_fields`), never a silent no-op. All telemetry
    egress uses the named `export:` map. Export definitions and explicit supported field projections
    are authored through the named exporter routes or source-fenced configuration document edits.
    Module-carried streams, produced fields and required pinned fields are published in the export
    form schema; lifecycle and restart requirements remain explicit in mutation responses.
    The settings endpoint exposes only the patchable advanced fields. The document-only
    `shutdown.deregister_delay` is captured at boot and requires restart.
    Within these settings, `advanced` is live EXCEPT `response_headers` (an old key whose home is
    `telemetry.response_headers`; a PUT naming it is carried there): `response_headers.server_timing` is
    baked into router middleware state at boot (same "config apply swaps `Arc<App>`, never the
    router" freezing as `max_inbound_concurrent`) and is not rebuilt by an apply.

        Attributes:
            applied (bool): `true` on a PUT that stored + swapped; `false` on a GET (a pure read).
            config_version (int):
            settings (Any): The current effective root-section overlay (only the fields the operator has set; base
                `config.yaml` stands for the rest). An arbitrary JSON object (the `RootSettings` projection),
                PROJECTED by `service::redact_settings_bags` through the secret rule (`v1/secret_rule.rs`): every
                secret position (a secret-named field, an undeclared key of a `settings:` bag) is
                `{set, secret_ref}`, never a value or a hash. Same on the GET and on the PUT echo.

                This field NAME is frozen wire and is the response ENVELOPE member, not a plugin settings
                bag; the redaction applies to the bags nested INSIDE it.
            configuration (ConfigSettingsViewConfiguration | Unset): Sanitized values captured from the installed config
                generation, bound to the response ETag; configured does not mean physically active.
            desired_revision (None | str | Unset): SHA256 content revision of the exact verified desired Store document;
                independent of the process-local config_version.
            desired_status (str | Unset):
            note (None | str | Unset): A human note describing the live-vs-reload split (absent on a GET).
            reload_to_apply (list[str] | Unset): Fields that were stored durably but are RESTART-TO-APPLY: a socket rebind,
                a TLS acceptor
                build and a store open all happen once at process start, so a `POST /config/reload` does NOT
                make them live; `POST /restart` (or a supervisor restart) does. Empty when the PUT touched
                only live-swappable fields (or on a GET). The field NAME is frozen wire; only this description
                changed.
            settings_source (str | Unset): desired_root_overlay on GET; settings never represents the full applied
                configuration.
    """

    applied: bool

    config_version: int

    settings: Any

    configuration: ConfigSettingsViewConfiguration | Unset = UNSET

    desired_revision: None | str | Unset = UNSET

    desired_status: str | Unset = UNSET

    note: None | str | Unset = UNSET

    reload_to_apply: list[str] | Unset = UNSET

    settings_source: str | Unset = UNSET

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

        settings = self.settings

        configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration, Unset):
            configuration = self.configuration.to_dict()

        desired_revision: None | str | Unset
        if isinstance(self.desired_revision, Unset):
            desired_revision = UNSET
        else:
            desired_revision = self.desired_revision

        desired_status = self.desired_status

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        reload_to_apply: list[str] | Unset = UNSET
        if not isinstance(self.reload_to_apply, Unset):
            reload_to_apply = self.reload_to_apply

        settings_source = self.settings_source

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["applied"] = applied
        field_dict["config_version"] = config_version
        field_dict["settings"] = settings
        if not isinstance(configuration, Unset):
            field_dict["configuration"] = configuration
        if not isinstance(desired_revision, Unset):
            field_dict["desired_revision"] = desired_revision
        if not isinstance(desired_status, Unset):
            field_dict["desired_status"] = desired_status
        if not isinstance(note, Unset):
            field_dict["note"] = note
        if not isinstance(reload_to_apply, Unset):
            field_dict["reload_to_apply"] = reload_to_apply
        if not isinstance(settings_source, Unset):
            field_dict["settings_source"] = settings_source

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigSettingsView.from_dict requires a mapping")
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

        settings = d.pop("settings")

        _configuration = d.pop("configuration", UNSET)
        configuration: ConfigSettingsViewConfiguration | Unset
        if isinstance(_configuration, Unset):
            configuration = UNSET
        else:
            configuration = ConfigSettingsViewConfiguration.from_dict(_configuration)

        desired_revision = _parse_desired_revision(d.pop("desired_revision", UNSET))

        desired_status = d.pop("desired_status", UNSET)
        if not isinstance(desired_status, Unset) and (not isinstance(desired_status, str)):
            raise TypeError("Expected a string for desired_status")

        note = _parse_note(d.pop("note", UNSET))

        _reload_to_apply = d.pop("reload_to_apply", UNSET)
        reload_to_apply: list[str] | Unset = UNSET
        if _reload_to_apply is not UNSET:
            if not isinstance(_reload_to_apply, list):
                raise TypeError("Expected a list for reload_to_apply")
            if not all(isinstance(item, str) for item in _reload_to_apply):
                raise TypeError("Invalid list element for reload_to_apply")
            reload_to_apply = cast("list[str]", _reload_to_apply)

        settings_source = d.pop("settings_source", UNSET)
        if not isinstance(settings_source, Unset) and (not isinstance(settings_source, str)):
            raise TypeError("Expected a string for settings_source")

        if cls is ConfigSettingsView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_settings_view = cls(
                applied,
                config_version,
                settings,
                configuration,
                desired_revision,
                desired_status,
                note,
                reload_to_apply,
                settings_source,
            )
        else:
            config_settings_view = cls(
                applied=applied,
                config_version=config_version,
                settings=settings,
                configuration=configuration,
                desired_revision=desired_revision,
                desired_status=desired_status,
                note=note,
                reload_to_apply=reload_to_apply,
                settings_source=settings_source,
            )

        if d or cls is not ConfigSettingsView:
            config_settings_view.additional_properties = d
        return config_settings_view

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
from ..models.config_settings_view_configuration import ConfigSettingsViewConfiguration
