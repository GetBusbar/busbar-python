from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigVersion")


@_attrs_define(repr=False)
class ConfigVersion:
    """One recorded config version: the metadata the versions LIST shows, plus the full hook-surface
    snapshot rollback restores. Never contains a secret (hook definitions are operator config:
    transports, grants, deadlines).

        Attributes:
            principal (str): The acting principal (audit attribution, same handle as the audit log).
            summary (str): Human summary of the mutation that produced this version (e.g. `hook.register hook:x`).
            ts (int): Unix seconds when the mutation committed.
            version (int): The `App.config_version` this snapshot corresponds to (monotonic per process).
    """

    principal: str

    summary: str

    ts: int

    version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.ts, int) or isinstance(self.ts, bool):
            raise TypeError("Expected an integer for ts")
        if self.ts < 0:
            raise ValueError("ts must be >= 0")
        if self.ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")
        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        principal = self.principal

        summary = self.summary

        if not isinstance(self.ts, int) or isinstance(self.ts, bool):
            raise TypeError("Expected an integer for ts")
        if self.ts < 0:
            raise ValueError("ts must be >= 0")
        if self.ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")
        ts = self.ts

        if not isinstance(self.version, int) or isinstance(self.version, bool):
            raise TypeError("Expected an integer for version")
        if self.version < 0:
            raise ValueError("version must be >= 0")
        if self.version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")
        version = self.version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["principal"] = principal
        field_dict["summary"] = summary
        field_dict["ts"] = ts
        field_dict["version"] = version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigVersion.from_dict requires a mapping")
        d = dict(src_dict)
        principal = d.pop("principal")
        if not isinstance(principal, str):
            raise TypeError("Expected a string for principal")

        summary = d.pop("summary")
        if not isinstance(summary, str):
            raise TypeError("Expected a string for summary")

        ts = d.pop("ts")
        if not isinstance(ts, int) or isinstance(ts, bool):
            raise TypeError("Expected an integer for ts")
        if ts < 0:
            raise ValueError("ts must be >= 0")
        if ts > 18446744073709551615:
            raise ValueError("ts must be <= 18446744073709551615")

        version = d.pop("version")
        if not isinstance(version, int) or isinstance(version, bool):
            raise TypeError("Expected an integer for version")
        if version < 0:
            raise ValueError("version must be >= 0")
        if version > 18446744073709551615:
            raise ValueError("version must be <= 18446744073709551615")

        if cls is ConfigVersion:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_version = cls(
                principal,
                summary,
                ts,
                version,
            )
        else:
            config_version = cls(
                principal=principal,
                summary=summary,
                ts=ts,
                version=version,
            )

        if d or cls is not ConfigVersion:
            config_version.additional_properties = d
        return config_version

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
