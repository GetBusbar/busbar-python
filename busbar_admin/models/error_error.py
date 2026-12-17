from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.error_error_details import ErrorErrorDetails


T = TypeVar("T", bound="ErrorError")


def _parse_reason(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for reason")
    return cast("None | str", data)


@_attrs_define(repr=False)
class ErrorError:
    """
    Attributes:
        code (str): Known server codes; forward-compatible readers preserve unknown code strings instead of failing the
            whole response.
        details (ErrorErrorDetails): Typed per reason (`x-busbar-reasons.<reason>.details_schema`); never a secret.
        message (str): Core-written English; never parsed, never plugin text.
        reason (None | str): A member of `components.x-busbar-reasons`; null only for `internal`.
        request_id (str): Equals the `X-Request-Id` header.
        retryable (bool):
    """

    code: str

    details: ErrorErrorDetails

    message: str

    reason: None | str

    request_id: str

    retryable: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        details = self.details.to_dict()

        message = self.message

        reason: None | str
        reason = self.reason

        request_id = self.request_id

        retryable = self.retryable

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["code"] = code
        field_dict["details"] = details
        field_dict["message"] = message
        field_dict["reason"] = reason
        field_dict["request_id"] = request_id
        field_dict["retryable"] = retryable

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ErrorError.from_dict requires a mapping")
        d = dict(src_dict)
        code = d.pop("code")
        if not isinstance(code, str):
            raise TypeError("Expected a string for code")

        details = ErrorErrorDetails.from_dict(d.pop("details"))

        message = d.pop("message")
        if not isinstance(message, str):
            raise TypeError("Expected a string for message")

        reason = _parse_reason(d.pop("reason"))

        request_id = d.pop("request_id")
        if not isinstance(request_id, str):
            raise TypeError("Expected a string for request_id")

        retryable = d.pop("retryable")
        if not isinstance(retryable, bool):
            raise TypeError("Expected a boolean for retryable")

        if cls is ErrorError:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            error_error = cls(
                code,
                details,
                message,
                reason,
                request_id,
                retryable,
            )
        else:
            error_error = cls(
                code=code,
                details=details,
                message=message,
                reason=reason,
                request_id=request_id,
                retryable=retryable,
            )

        if d or cls is not ErrorError:
            error_error.additional_properties = d
        return error_error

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
from ..models.error_error_details import ErrorErrorDetails
