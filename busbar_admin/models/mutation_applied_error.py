from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.mutation_applied_error_error import MutationAppliedErrorError


T = TypeVar("T", bound="MutationAppliedError")


@_attrs_define(repr=False)
class MutationAppliedError:
    """The key mutation is known committed; a later cache/readback step failed. This is not a rejected/no-effect mutation.
    Reconcile the named resource. Rotation's new secret is not recoverable from this response; never repeat the old
    action to rotate again.

        Attributes:
            credential_recoverable (Literal[False]):
            effect (Literal['applied']):
            error (MutationAppliedErrorError):
            operation (str):
            recovery (str):
            resource (str): Non-secret key:<id> identity
    """

    credential_recoverable: Literal[False]

    effect: Literal["applied"]

    error: MutationAppliedErrorError

    operation: str

    recovery: str

    resource: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential_recoverable = self.credential_recoverable

        effect = self.effect

        error = self.error.to_dict()

        operation = self.operation

        recovery = self.recovery

        resource = self.resource

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["credential_recoverable"] = credential_recoverable
        field_dict["effect"] = effect
        field_dict["error"] = error
        field_dict["operation"] = operation
        field_dict["recovery"] = recovery
        field_dict["resource"] = resource

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("MutationAppliedError.from_dict requires a mapping")
        d = dict(src_dict)
        credential_recoverable = cast("Literal[False]", d.pop("credential_recoverable"))
        if credential_recoverable is not False:
            raise ValueError("credential_recoverable must match const False")

        effect = cast("Literal['applied']", d.pop("effect"))
        if effect != "applied":
            raise ValueError("effect must match const 'applied'")

        error = MutationAppliedErrorError.from_dict(d.pop("error"))

        operation = d.pop("operation")
        if not isinstance(operation, str):
            raise TypeError("Expected a string for operation")

        recovery = d.pop("recovery")
        if not isinstance(recovery, str):
            raise TypeError("Expected a string for recovery")

        resource = d.pop("resource")
        if not isinstance(resource, str):
            raise TypeError("Expected a string for resource")

        if cls is MutationAppliedError:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            mutation_applied_error = cls(
                credential_recoverable,
                effect,
                error,
                operation,
                recovery,
                resource,
            )
        else:
            mutation_applied_error = cls(
                credential_recoverable=credential_recoverable,
                effect=effect,
                error=error,
                operation=operation,
                recovery=recovery,
                resource=resource,
            )

        if d or cls is not MutationAppliedError:
            mutation_applied_error.additional_properties = d
        return mutation_applied_error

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
from ..models.mutation_applied_error_error import MutationAppliedErrorError
