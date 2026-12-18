from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.error_error import ErrorError


T = TypeVar("T", bound="Error")

_CATALOG_CODE_PATTERN = re.compile(r"^BUSBAR-[0-9]{4}$")


def _validate_catalog_code(value: Any) -> None:
    if not isinstance(value, str):
        raise TypeError("Expected a string for code")
    if _CATALOG_CODE_PATTERN.fullmatch(value) is None:
        raise ValueError("code must match ^BUSBAR-[0-9]{4}$")


@_attrs_define(repr=False)
class Error:
    """
    Attributes:
        code (str): The catalog code of this refusal; its page is
            https://getbusbar.com/docs/<major.minor>/errors/<code>.
        error (ErrorError):
    """

    code: str

    error: ErrorError

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        _validate_catalog_code(self.code)

    def to_dict(self) -> dict[str, Any]:
        _validate_catalog_code(self.code)
        code = self.code

        error = self.error.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["code"] = code
        field_dict["error"] = error

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("Error.from_dict requires a mapping")
        d = dict(src_dict)
        code = d.pop("code")
        if not isinstance(code, str):
            raise TypeError("Expected a string for code")
        _validate_catalog_code(code)

        error = ErrorError.from_dict(d.pop("error"))

        if cls is Error:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            error = cls(
                code,
                error,
            )
        else:
            error = cls(
                code=code,
                error=error,
            )

        if d or cls is not Error:
            error.additional_properties = d
        return error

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
from ..models.error_error import ErrorError
