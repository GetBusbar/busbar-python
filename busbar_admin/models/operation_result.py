from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="OperationResult")


def _parse_incarnation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for incarnation")
    return cast("None | str", data)


@_attrs_define(repr=False)
class OperationResult:
    """A completed operation's outcome, so a client never re-reads `GET /info` to learn completion.

    Attributes:
        config_generation (int): For a restart, the new process's configuration generation; for any other operation, the
            generation it left.
        incarnation (None | str): The incarnation a restart's new process serves as (the reply's `incarnation_before` is
            the one that drained); `null` for an operation that did not change process.
    """

    config_generation: int

    incarnation: None | str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")
        config_generation = self.config_generation

        incarnation: None | str
        incarnation = self.incarnation

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config_generation"] = config_generation
        field_dict["incarnation"] = incarnation

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("OperationResult.from_dict requires a mapping")
        d = dict(src_dict)
        config_generation = d.pop("config_generation")
        if not isinstance(config_generation, int) or isinstance(config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")

        incarnation = _parse_incarnation(d.pop("incarnation"))

        if cls is OperationResult:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            operation_result = cls(
                config_generation,
                incarnation,
            )
        else:
            operation_result = cls(
                config_generation=config_generation,
                incarnation=incarnation,
            )

        if d or cls is not OperationResult:
            operation_result.additional_properties = d
        return operation_result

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
