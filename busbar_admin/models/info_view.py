from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_info import BuildInfo
    from ..models.topology_info import TopologyInfo


T = TypeVar("T", bound="InfoView")


@_attrs_define(repr=False)
class InfoView:
    """The compiled-in plugin catalog + topology + uptime returned by `GET /api/v1/admin/info`. Powers
    version negotiation for tooling AND the compliance-by-compilation proof: `auth_modules`/`hook_plugins` reflect
    the ACTUAL binary (feature-gated at compile time), not config, so `--no-default-features` shows a
    provably smaller surface. No LLM content, ever.

        Attributes:
            version (str): busbar semantic version (`CARGO_PKG_VERSION`).
            build (BuildInfo): The compiled-in feature proof (`InfoView.build`).
            uptime_seconds (int | None): Seconds since process start, or `None` if the start instant was never stamped.
            started_at (int | None): Epoch seconds of process start, the BOOT EPOCH marker: `config_version` (and any
                process-local counter) resets on restart, so a consumer that sees `started_at` change knows
                to read a counter reset as "new epoch", never as "reverted".
            process_boot_nonce (None | str): Random 128-bit process generation, shared with `GET /telemetry` and available
                even when
                metrics are disabled. Stable across configuration reloads; a new process generates a new
                nonce. Null when OS randomness failed; clients must not fabricate a restart identity.
            topology (TopologyInfo): Pool/model/provider counts (`InfoView.topology`).
            config_persistence (bool): Whether config-overlay persistence is enabled, i.e. the config is MUTABLE with a
                writable
                `config.overlay` backend: `true` = API-applied config changes are durable across restarts;
                `false` = the config is LOCKED (`config.locked: true`) and admin-API config mutations are
                refused. Lets tooling tell an operator whether runtime changes are accepted and durable.
            config_version (int): Monotonic config version: `0` at boot, +1 per API config apply. Drift-detection: re-read
                and
                compare to tell whether the running config changed. Process-local (resets on restart).
    """

    version: str

    build: BuildInfo

    uptime_seconds: int | None

    started_at: int | None

    process_boot_nonce: None | str | Unset

    topology: TopologyInfo

    config_persistence: bool

    config_version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        build = self.build.to_dict()

        uptime_seconds: int | None
        uptime_seconds = self.uptime_seconds

        started_at: int | None
        started_at = self.started_at

        if isinstance(self.process_boot_nonce, Unset):
            process_boot_nonce = UNSET
        else:
            process_boot_nonce: None | str
            process_boot_nonce = self.process_boot_nonce

        topology = self.topology.to_dict()

        config_persistence = self.config_persistence

        config_version = self.config_version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["version"] = version
        field_dict["build"] = build
        field_dict["uptime_seconds"] = uptime_seconds
        field_dict["started_at"] = started_at
        field_dict["topology"] = topology
        field_dict["config_persistence"] = config_persistence
        field_dict["config_version"] = config_version
        if not isinstance(process_boot_nonce, Unset):
            field_dict["process_boot_nonce"] = process_boot_nonce

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InfoView.from_dict requires a mapping")
        d = dict(src_dict)
        version = d.pop("version")

        build = BuildInfo.from_dict(d.pop("build"))

        uptime_seconds = cast("int | None", d.pop("uptime_seconds"))

        started_at = cast("int | None", d.pop("started_at"))

        if "process_boot_nonce" not in d:
            process_boot_nonce = UNSET
        else:
            process_boot_nonce = cast("None | str", d.pop("process_boot_nonce"))

        topology = TopologyInfo.from_dict(d.pop("topology"))

        config_persistence = d.pop("config_persistence")

        config_version = d.pop("config_version")

        if cls is InfoView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            info_view = cls(
                version,
                build,
                uptime_seconds,
                started_at,
                process_boot_nonce,
                topology,
                config_persistence,
                config_version,
            )
        else:
            info_view = cls(
                version=version,
                build=build,
                uptime_seconds=uptime_seconds,
                started_at=started_at,
                process_boot_nonce=process_boot_nonce,
                topology=topology,
                config_persistence=config_persistence,
                config_version=config_version,
            )

        if d or cls is not InfoView:
            info_view.additional_properties = d
        return info_view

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
from ..models.build_info import BuildInfo
from ..models.topology_info import TopologyInfo
