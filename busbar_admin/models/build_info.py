from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.loaded_plugin import LoadedPlugin


T = TypeVar("T", bound="BuildInfo")


def _parse_executable_sha256(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for executable_sha256")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class BuildInfo:
    """The compiled-in feature proof (`InfoView.build`): what this binary links, read from the binary,
    never from configuration, so a smaller build provably shows a smaller surface. No request content.

        Attributes:
            arch (str): The CPU architecture this binary was compiled for (`std::env::consts::ARCH`, such as
                `x86_64` or `aarch64`).
            auth_modules (list[str]): Auth modules baked into this binary: the built-in `keys` module, then every linked
                auth
                row that declares itself an inbound auth-chain module.
            hook_plugins (list[str]): Hook plugins baked into this binary: the name of every linked plugin row of kind
                `hook`.
                Hooks ship as native images loaded from the plugins directory, not linked rows, so a
                default build links none and this is empty.
            plugins_loaded (list[LoadedPlugin]): Every plugin the plugins directory admitted, sorted by `file`. Linked rows
                are not listed.
            weighted_floor (bool): The inline smooth weighted round-robin floor: always `true` (compiled in unconditionally,
                not removable).
            executable_sha256 (None | str | Unset): Lowercase hex SHA-256 of the running executable image, read once at boot
                from
                `/proc/self/exe`. Absent when that read failed and on a platform without `/proc/self/exe`.
    """

    arch: str

    auth_modules: list[str]

    hook_plugins: list[str]

    plugins_loaded: list[LoadedPlugin]

    weighted_floor: bool

    executable_sha256: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arch = self.arch

        auth_modules = self.auth_modules

        hook_plugins = self.hook_plugins

        plugins_loaded = [plugins_loaded_item_data.to_dict() for plugins_loaded_item_data in self.plugins_loaded]

        weighted_floor = self.weighted_floor

        executable_sha256: None | str | Unset
        if isinstance(self.executable_sha256, Unset):
            executable_sha256 = UNSET
        else:
            executable_sha256 = self.executable_sha256

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["arch"] = arch
        field_dict["auth_modules"] = auth_modules
        field_dict["hook_plugins"] = hook_plugins
        field_dict["plugins_loaded"] = plugins_loaded
        field_dict["weighted_floor"] = weighted_floor
        if not isinstance(executable_sha256, Unset):
            field_dict["executable_sha256"] = executable_sha256

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("BuildInfo.from_dict requires a mapping")
        d = dict(src_dict)
        arch = d.pop("arch")
        if not isinstance(arch, str):
            raise TypeError("Expected a string for arch")

        _auth_modules = d.pop("auth_modules")
        if not isinstance(_auth_modules, list):
            raise TypeError("Expected a list for auth_modules")
        if not all(isinstance(item, str) for item in _auth_modules):
            raise TypeError("Invalid list element for auth_modules")
        auth_modules = cast("list[str]", _auth_modules)

        _hook_plugins = d.pop("hook_plugins")
        if not isinstance(_hook_plugins, list):
            raise TypeError("Expected a list for hook_plugins")
        if not all(isinstance(item, str) for item in _hook_plugins):
            raise TypeError("Invalid list element for hook_plugins")
        hook_plugins = cast("list[str]", _hook_plugins)

        _plugins_loaded = d.pop("plugins_loaded")
        if not isinstance(_plugins_loaded, list):
            raise TypeError("Expected a list for plugins_loaded")
        plugins_loaded = [
            LoadedPlugin.from_dict(plugins_loaded_item_data) for plugins_loaded_item_data in _plugins_loaded
        ]

        weighted_floor = d.pop("weighted_floor")
        if not isinstance(weighted_floor, bool):
            raise TypeError("Expected a boolean for weighted_floor")

        executable_sha256 = _parse_executable_sha256(d.pop("executable_sha256", UNSET))

        if isinstance(executable_sha256, str) and re.fullmatch("^[0-9a-f]{64}$", executable_sha256) is None:
            raise ValueError("Invalid value for executable_sha256")

        if cls is BuildInfo:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            build_info = cls(
                arch,
                auth_modules,
                hook_plugins,
                plugins_loaded,
                weighted_floor,
                executable_sha256,
            )
        else:
            build_info = cls(
                arch=arch,
                auth_modules=auth_modules,
                hook_plugins=hook_plugins,
                plugins_loaded=plugins_loaded,
                weighted_floor=weighted_floor,
                executable_sha256=executable_sha256,
            )

        if d or cls is not BuildInfo:
            build_info.additional_properties = d
        return build_info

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
from ..models.loaded_plugin import LoadedPlugin
