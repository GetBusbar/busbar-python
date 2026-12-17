from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigValidateView")


@_attrs_define(repr=False)
class ConfigValidateView:
    """The result of `POST /api/v1/admin/config/validate`, a DRY-RUN: does a proposed config resolve +
    validate, WITHOUT applying anything. `ok` is the verdict; `errors` lists every structural/resolution
    failure at once (empty when `ok`). A well-formed request always returns 200 with this view (a valid
    request that describes an INVALID config is `ok: false`, not an HTTP error); only a MALFORMED request
    body is an `invalid_request`. Env-var interpolation is out of scope; this checks structure and
    cross-reference resolution, not runtime secret presence.

        Attributes:
            errors (list[str]):
            ok (bool):
    """

    errors: list[str]

    ok: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        errors = self.errors

        ok = self.ok

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["errors"] = errors
        field_dict["ok"] = ok

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigValidateView.from_dict requires a mapping")
        d = dict(src_dict)
        _errors = d.pop("errors")
        if not isinstance(_errors, list):
            raise TypeError("Expected a list for errors")
        if not all(isinstance(item, str) for item in _errors):
            raise TypeError("Invalid list element for errors")
        errors = cast("list[str]", _errors)

        ok = d.pop("ok")
        if not isinstance(ok, bool):
            raise TypeError("Expected a boolean for ok")

        if cls is ConfigValidateView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_validate_view = cls(
                errors,
                ok,
            )
        else:
            config_validate_view = cls(
                errors=errors,
                ok=ok,
            )

        if d or cls is not ConfigValidateView:
            config_validate_view.additional_properties = d
        return config_validate_view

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
