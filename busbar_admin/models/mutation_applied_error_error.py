from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="MutationAppliedErrorError")


@_attrs_define(repr=False)
class MutationAppliedErrorError:
    """
    Attributes:
        code (Literal['mutation_applied']):
        message (str):
    """

    code: Literal["mutation_applied"]

    message: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["code"] = code
        field_dict["message"] = message

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MutationAppliedErrorError.from_dict requires a mapping")
        d = dict(src_dict)
        code = cast("Literal['mutation_applied']", d.pop("code"))
        if code != "mutation_applied":
            raise ValueError("code must match const 'mutation_applied'")

        message = d.pop("message")
        if not isinstance(message, str):
            raise TypeError("Expected a string for message")

        if cls is MutationAppliedErrorError:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            mutation_applied_error_error = cls(
                code,
                message,
            )
        else:
            mutation_applied_error_error = cls(
                code=code,
                message=message,
            )

        if d or cls is not MutationAppliedErrorError:
            mutation_applied_error_error.additional_properties = d
        return mutation_applied_error_error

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
