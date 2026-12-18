from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigRollbackView")


@_attrs_define(repr=False)
class ConfigRollbackView:
    """`POST /config/rollback`: restore-a-retained-version result (the restored version + the NEW
    config version the rollback produced).

        Attributes:
            config_version (int):
            restored_version (int):
    """

    config_version: int

    restored_version: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        if not isinstance(self.restored_version, int) or isinstance(self.restored_version, bool):
            raise TypeError("Expected an integer for restored_version")
        if self.restored_version < 0:
            raise ValueError("restored_version must be >= 0")
        if self.restored_version > 18446744073709551615:
            raise ValueError("restored_version must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        if self.config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")
        config_version = self.config_version

        if not isinstance(self.restored_version, int) or isinstance(self.restored_version, bool):
            raise TypeError("Expected an integer for restored_version")
        if self.restored_version < 0:
            raise ValueError("restored_version must be >= 0")
        if self.restored_version > 18446744073709551615:
            raise ValueError("restored_version must be <= 18446744073709551615")
        restored_version = self.restored_version

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config_version"] = config_version
        field_dict["restored_version"] = restored_version

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigRollbackView.from_dict requires a mapping")
        d = dict(src_dict)
        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")
        if config_version > 18446744073709551615:
            raise ValueError("config_version must be <= 18446744073709551615")

        restored_version = d.pop("restored_version")
        if not isinstance(restored_version, int) or isinstance(restored_version, bool):
            raise TypeError("Expected an integer for restored_version")
        if restored_version < 0:
            raise ValueError("restored_version must be >= 0")
        if restored_version > 18446744073709551615:
            raise ValueError("restored_version must be <= 18446744073709551615")

        if cls is ConfigRollbackView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_rollback_view = cls(
                config_version,
                restored_version,
            )
        else:
            config_rollback_view = cls(
                config_version=config_version,
                restored_version=restored_version,
            )

        if d or cls is not ConfigRollbackView:
            config_rollback_view.additional_properties = d
        return config_rollback_view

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
