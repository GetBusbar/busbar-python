from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.plugin_trust_view import PluginTrustView


T = TypeVar("T", bound="PluginInstallView")


def _parse_publisher(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for publisher")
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
class PluginInstallView:
    """The result of installing a dynamic-library store plugin (`POST /api/v1/admin/plugins`). The
    engine RE-VERIFIED the uploaded bytes against the running trust posture (the client is never
    trusted), validated the ABI handshake, and atomically wrote the library (+ its manifest sidecar)
    into the plugins directory. `active` takes effect on the next store (re)load; a store change
    applies on restart / `store.module` apply, not as a hot swap (design: store install is
    boot-time/config-apply). Additive-only; never a secret.

        Attributes:
            file (str): The library FILENAME written into the plugins directory (the handle `DELETE` takes).
            interface_version (int): The store C-ABI (`interface_version`) the engine validated the library against.
            name (str): The plugin name from its manifest (or the filename when unsigned).
            note (str): A human note: this install is durable in the folder but takes effect on the next store (re)load.
            trust (PluginTrustView): Signed admin image trust evidence (ADMIN-API-1.6.r5 §16.3). Signature presence
                is informational; only a satisfying verifier result supplies a fingerprint.
            publisher (None | str | Unset): The manifest-declared publisher; trust evidence determines verified attribution.
            version (None | str | Unset): The manifest version, when the upload carried a signed manifest.
    """

    file: str

    interface_version: int

    name: str

    note: str

    trust: PluginTrustView

    publisher: None | str | Unset = UNSET

    version: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.interface_version, int) or isinstance(self.interface_version, bool):
            raise TypeError("Expected an integer for interface_version")
        if self.interface_version < 0:
            raise ValueError("interface_version must be >= 0")
        if self.interface_version > 4294967295:
            raise ValueError("interface_version must be <= 4294967295")

    def to_dict(self) -> dict[str, Any]:
        file = self.file

        if not isinstance(self.interface_version, int) or isinstance(self.interface_version, bool):
            raise TypeError("Expected an integer for interface_version")
        if self.interface_version < 0:
            raise ValueError("interface_version must be >= 0")
        if self.interface_version > 4294967295:
            raise ValueError("interface_version must be <= 4294967295")
        interface_version = self.interface_version

        name = self.name

        note = self.note

        trust = self.trust.to_dict()

        publisher: None | str | Unset
        if isinstance(self.publisher, Unset):
            publisher = UNSET
        else:
            publisher = self.publisher

        version: None | str | Unset
        if isinstance(self.version, Unset):
            version = UNSET
        else:
            version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["file"] = file
        field_dict["interface_version"] = interface_version
        field_dict["name"] = name
        field_dict["note"] = note
        field_dict["trust"] = trust
        if not isinstance(publisher, Unset):
            field_dict["publisher"] = publisher
        if not isinstance(version, Unset):
            field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PluginInstallView.from_dict requires a mapping")
        d = dict(src_dict)
        file = d.pop("file")
        if not isinstance(file, str):
            raise TypeError("Expected a string for file")

        interface_version = d.pop("interface_version")
        if not isinstance(interface_version, int) or isinstance(interface_version, bool):
            raise TypeError("Expected an integer for interface_version")
        if interface_version < 0:
            raise ValueError("interface_version must be >= 0")
        if interface_version > 4294967295:
            raise ValueError("interface_version must be <= 4294967295")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        note = d.pop("note")
        if not isinstance(note, str):
            raise TypeError("Expected a string for note")

        trust = PluginTrustView.from_dict(d.pop("trust"))

        publisher = _parse_publisher(d.pop("publisher", UNSET))

        version = _parse_version(d.pop("version", UNSET))

        if cls is PluginInstallView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            plugin_install_view = cls(
                file,
                interface_version,
                name,
                note,
                trust,
                publisher,
                version,
            )
        else:
            plugin_install_view = cls(
                file=file,
                interface_version=interface_version,
                name=name,
                note=note,
                trust=trust,
                publisher=publisher,
                version=version,
            )

        if d or cls is not PluginInstallView:
            plugin_install_view.additional_properties = d
        return plugin_install_view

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
from ..models.plugin_trust_view import PluginTrustView
