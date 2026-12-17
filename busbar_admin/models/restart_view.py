from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="RestartView")


def _parse_incarnation_before(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for incarnation_before")
    return cast("None | str", data)


def _parse_operation_key(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for operation_key")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class RestartView:
    """`POST /restart`: accepted-and-draining result.

    Attributes:
        incarnation_before (None | str): The incarnation that accepted this restart and is draining. `null` when the
            process has
            no incarnation to name.
        note (str):
        restarting (bool):
        operation_key (None | str | Unset): The `Idempotency-Key` this restart was sent with: `GET /operations/{key}`
            gives its
            `result` (the new incarnation) once the restarted process serves. Omitted when the
            request carried none.
    """

    incarnation_before: None | str

    note: str

    restarting: bool

    operation_key: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incarnation_before: None | str
        incarnation_before = self.incarnation_before

        note = self.note

        restarting = self.restarting

        operation_key: None | str | Unset
        if isinstance(self.operation_key, Unset):
            operation_key = UNSET
        else:
            operation_key = self.operation_key

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["incarnation_before"] = incarnation_before
        field_dict["note"] = note
        field_dict["restarting"] = restarting
        if not isinstance(operation_key, Unset):
            field_dict["operation_key"] = operation_key

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RestartView.from_dict requires a mapping")
        d = dict(src_dict)

        incarnation_before = _parse_incarnation_before(d.pop("incarnation_before"))

        note = d.pop("note")
        if not isinstance(note, str):
            raise TypeError("Expected a string for note")

        restarting = d.pop("restarting")
        if not isinstance(restarting, bool):
            raise TypeError("Expected a boolean for restarting")

        operation_key = _parse_operation_key(d.pop("operation_key", UNSET))

        if cls is RestartView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            restart_view = cls(
                incarnation_before,
                note,
                restarting,
                operation_key,
            )
        else:
            restart_view = cls(
                incarnation_before=incarnation_before,
                note=note,
                restarting=restarting,
                operation_key=operation_key,
            )

        if d or cls is not RestartView:
            restart_view.additional_properties = d
        return restart_view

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
