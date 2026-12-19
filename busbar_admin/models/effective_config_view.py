from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.auth_view import AuthView
    from ..models.effective_config_view_planes import EffectiveConfigViewPlanes
    from ..models.hook_view import HookView
    from ..models.library_entry_view import LibraryEntryView
    from ..models.provider_view import ProviderView


T = TypeVar("T", bound="EffectiveConfigView")


def _parse_config_digest(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for config_digest")
    return cast("None | str", data)


@_attrs_define(repr=False)
class EffectiveConfigView:
    """The EFFECTIVE config snapshot (`GET /api/v1/admin/config`): the running configuration as busbar
    resolved it, for drift detection (compare against your desired config) and one-shot inspection.
    Composed from the same REDACTED reads as the individual endpoints (auth chain names, provider
    library, hook definitions, global-hook wiring, each plane's own section), so it carries NO
    secret: no client tokens, no provider keys, no hook payloads. Core speaks the seven kinds only:
    what a plane configures (a plane's own member sets and members, say) rides opaque under `planes`.
    Additive-only; the source-layer annotation (base vs overlay) lands with the config overlay
    substrate.

        Attributes:
            auth (AuthView): The ingress auth chain read (`GET /api/v1/admin/auth`): the ordered module names that
                authenticate
                callers + the upstream-credential mode. Never a secret: module names and the mode are config
                identifiers, not credentials. An empty `chain` is the open front door (admits every request).
            config_digest (None | str): The digest of the effective configuration of this read's generation (see
                `InfoView.config_digest`): compare it with a desired configuration's digest to detect
                drift. Null when the generation captured no configured view.
            config_generation (int): The durable config generation at the time of this read (see
                `InfoView.config_generation`):
                the number inside the config-plane ETag, and the one to compare across reads and restarts.
            global_hooks (list[str]): Names fired on EVERY request: the hooks attached at the reserved all-member-sets key
                `<root term>.hooks:` in `config.yaml` (the 1.5.3 replacement for the DELETED `global_hooks:` key; that key no
                longer parses), plus any hook this API declares with `global: true`. The response FIELD name
                stays `global_hooks`; only the config-file spelling changed.
            hooks (list[HookView]):
            library (list[LibraryEntryView]): The effective connection library, one row per entry, by name: the deployed
                entries and the
                shipped-only catalog entries. Empty when the generation captured no configured view.
            planes (EffectiveConfigViewPlanes): Each configured plane's own configuration, keyed by its instance id: exactly
                the `config`
                `GET /kinds/{kind}/instances/{id}` serves for that plane (its declared root section and the
                sections it owns, under the secret rule). Core does not read inside it.
            providers (list[ProviderView]):
            version (int): The `config_version` at the time of this read: a per-process counter, `0` for the first
                configuration a process builds and raised by one for each configuration it publishes. It is
                lost on restart and not shared between engines; `GET /info` does not report it. To ask
                whether the configuration changed since an earlier read, compare `config_generation`.
            reload_to_apply (list[str] | Unset): The plane sections the running configuration writes whose plane the process
                did not open at
                boot: a plane is opened once, at process start, when its section is configured, so each is
                stored and validated but serves nothing until the next RESTART. Omitted when none.
    """

    auth: AuthView

    config_digest: None | str

    config_generation: int

    global_hooks: list[str]

    hooks: list[HookView]

    library: list[LibraryEntryView]

    planes: EffectiveConfigViewPlanes

    providers: list[ProviderView]

    version: int

    reload_to_apply: list[str] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")
        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        auth = self.auth.to_dict()

        config_digest: None | str
        config_digest = self.config_digest

        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")
        config_generation = self.config_generation

        global_hooks = self.global_hooks

        hooks = [hooks_item_data.to_dict() for hooks_item_data in self.hooks]

        library = [library_item_data.to_dict() for library_item_data in self.library]

        planes = self.planes.to_dict()

        providers = [providers_item_data.to_dict() for providers_item_data in self.providers]

        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")
        version = self.version

        reload_to_apply: list[str] | Unset = UNSET
        if not isinstance(self.reload_to_apply, Unset):
            reload_to_apply = self.reload_to_apply

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["auth"] = auth
        field_dict["config_digest"] = config_digest
        field_dict["config_generation"] = config_generation
        field_dict["global_hooks"] = global_hooks
        field_dict["hooks"] = hooks
        field_dict["library"] = library
        field_dict["planes"] = planes
        field_dict["providers"] = providers
        field_dict["version"] = version
        if not isinstance(reload_to_apply, Unset):
            field_dict["reload_to_apply"] = reload_to_apply

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("EffectiveConfigView.from_dict requires a mapping")
        d = dict(src_dict)
        auth = AuthView.from_dict(d.pop("auth"))

        config_digest = _parse_config_digest(d.pop("config_digest"))

        if isinstance(config_digest, str) and re.fullmatch("^[0-9a-f]{64}$", config_digest) is None:
            raise ValueError("Invalid value for config_digest")

        config_generation = d.pop("config_generation")
        if not isinstance(config_generation, int) or isinstance(config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")

        _global_hooks = d.pop("global_hooks")
        if not isinstance(_global_hooks, list):
            raise TypeError("Expected a list for global_hooks")
        if not all(isinstance(item, str) for item in _global_hooks):
            raise TypeError("Invalid list element for global_hooks")
        global_hooks = cast("list[str]", _global_hooks)

        _hooks = d.pop("hooks")
        if not isinstance(_hooks, list):
            raise TypeError("Expected a list for hooks")
        hooks = [HookView.from_dict(hooks_item_data) for hooks_item_data in _hooks]

        _library = d.pop("library")
        if not isinstance(_library, list):
            raise TypeError("Expected a list for library")
        library = [LibraryEntryView.from_dict(library_item_data) for library_item_data in _library]

        planes = EffectiveConfigViewPlanes.from_dict(d.pop("planes"))

        _providers = d.pop("providers")
        if not isinstance(_providers, list):
            raise TypeError("Expected a list for providers")
        providers = [ProviderView.from_dict(providers_item_data) for providers_item_data in _providers]

        version = d.pop("version")
        if not isinstance(version, int) or isinstance(version, bool):
            raise TypeError("Expected an integer for version")
        if version < 0:
            raise ValueError("version must be >= 0")
        if version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")

        _reload_to_apply = d.pop("reload_to_apply", UNSET)
        reload_to_apply: list[str] | Unset = UNSET
        if _reload_to_apply is not UNSET:
            if not isinstance(_reload_to_apply, list):
                raise TypeError("Expected a list for reload_to_apply")
            if not all(isinstance(item, str) for item in _reload_to_apply):
                raise TypeError("Invalid list element for reload_to_apply")
            reload_to_apply = cast("list[str]", _reload_to_apply)

        if cls is EffectiveConfigView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            effective_config_view = cls(
                auth,
                config_digest,
                config_generation,
                global_hooks,
                hooks,
                library,
                planes,
                providers,
                version,
                reload_to_apply,
            )
        else:
            effective_config_view = cls(
                auth=auth,
                config_digest=config_digest,
                config_generation=config_generation,
                global_hooks=global_hooks,
                hooks=hooks,
                library=library,
                planes=planes,
                providers=providers,
                version=version,
                reload_to_apply=reload_to_apply,
            )

        if d or cls is not EffectiveConfigView:
            effective_config_view.additional_properties = d
        return effective_config_view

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
from ..models.auth_view import AuthView
from ..models.effective_config_view_planes import EffectiveConfigViewPlanes
from ..models.hook_view import HookView
from ..models.library_entry_view import LibraryEntryView
from ..models.provider_view import ProviderView
