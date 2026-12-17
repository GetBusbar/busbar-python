from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.operation_result import OperationResult


T = TypeVar("T", bound="OperationView")


def _parse_audit_seq(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for audit_seq")
    return cast("int | None", data)


def _parse_completed_at(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for completed_at")
    return cast("int | None", data)


def _parse_config_generation(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for config_generation")
    return cast("int | None", data)


def _parse_result(data: object) -> None | OperationResult:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            result_type_0 = OperationResult.from_dict(data)

            return result_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for result") from _last_err
    raise ValueError("Invalid value for result")


def _parse_status(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for status")
    return cast("int | None", data)


@_attrs_define(repr=False)
class OperationView:
    """`GET /operations/{key}`: one idempotent operation record.

    Attributes:
        audit_seq (int | None):
        completed_at (int | None):
        config_generation (int | None):
        idempotency_key (str):
        operation_id (str):
        principal (str):
        received_at (int):
        request_sha256 (str):
        response (Any): The stored response body; `null` while in flight.
        result (None | OperationResult): What serves once an applied operation has completed, worked out when read;
            `null` while
            in flight, when rejected, and while an accepted restart is still draining.
        state (str): Where an idempotent operation stands.
        status (int | None):
    """

    audit_seq: int | None

    completed_at: int | None

    config_generation: int | None

    idempotency_key: str

    operation_id: str

    principal: str

    received_at: int

    request_sha256: str

    response: Any

    result: None | OperationResult

    state: str

    status: int | None

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audit_seq: int | None
        audit_seq = self.audit_seq

        completed_at: int | None
        completed_at = self.completed_at

        config_generation: int | None
        config_generation = self.config_generation

        idempotency_key = self.idempotency_key

        operation_id = self.operation_id

        principal = self.principal

        received_at = self.received_at

        request_sha256 = self.request_sha256

        response = self.response

        result: dict[str, Any] | None
        if isinstance(self.result, OperationResult):
            result = self.result.to_dict()
        else:
            result = self.result

        state = self.state

        status: int | None
        status = self.status

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["audit_seq"] = audit_seq
        field_dict["completed_at"] = completed_at
        field_dict["config_generation"] = config_generation
        field_dict["idempotency_key"] = idempotency_key
        field_dict["operation_id"] = operation_id
        field_dict["principal"] = principal
        field_dict["received_at"] = received_at
        field_dict["request_sha256"] = request_sha256
        field_dict["response"] = response
        field_dict["result"] = result
        field_dict["state"] = state
        field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("OperationView.from_dict requires a mapping")
        d = dict(src_dict)

        audit_seq = _parse_audit_seq(d.pop("audit_seq"))

        completed_at = _parse_completed_at(d.pop("completed_at"))

        config_generation = _parse_config_generation(d.pop("config_generation"))

        idempotency_key = d.pop("idempotency_key")
        if not isinstance(idempotency_key, str):
            raise TypeError("Expected a string for idempotency_key")

        operation_id = d.pop("operation_id")
        if not isinstance(operation_id, str):
            raise TypeError("Expected a string for operation_id")

        principal = d.pop("principal")
        if not isinstance(principal, str):
            raise TypeError("Expected a string for principal")

        received_at = d.pop("received_at")
        if not isinstance(received_at, int) or isinstance(received_at, bool):
            raise TypeError("Expected an integer for received_at")

        request_sha256 = d.pop("request_sha256")
        if not isinstance(request_sha256, str):
            raise TypeError("Expected a string for request_sha256")

        response = d.pop("response")

        result = _parse_result(d.pop("result"))

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        status = _parse_status(d.pop("status"))

        if cls is OperationView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            operation_view = cls(
                audit_seq,
                completed_at,
                config_generation,
                idempotency_key,
                operation_id,
                principal,
                received_at,
                request_sha256,
                response,
                result,
                state,
                status,
            )
        else:
            operation_view = cls(
                audit_seq=audit_seq,
                completed_at=completed_at,
                config_generation=config_generation,
                idempotency_key=idempotency_key,
                operation_id=operation_id,
                principal=principal,
                received_at=received_at,
                request_sha256=request_sha256,
                response=response,
                result=result,
                state=state,
                status=status,
            )

        if d or cls is not OperationView:
            operation_view.additional_properties = d
        return operation_view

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
from ..models.operation_result import OperationResult
