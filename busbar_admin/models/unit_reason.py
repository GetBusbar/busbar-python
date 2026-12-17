from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="UnitReason")


def _parse_stage(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for stage")
    return cast("None | str", data)


def _parse_hook(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for hook")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class UnitReason:
    """Why a unit did not complete.

    Attributes:
        class_ (str): `client`, `policy`, `upstream` or `engine`.
        code (str): The reason code (`components.x-busbar-unit-reasons`).
        stage (None | str): The step it ended at, when it ended at one.
        hook (None | str | Unset): The hook that vetoed the unit, by the key the deployment configured it under. Absent
            when
            a hook did not refuse it (and on a record sealed before the hook rows carried their
            decision).
    """

    class_: str

    code: str

    stage: None | str

    hook: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_ = self.class_

        code = self.code

        stage: None | str
        stage = self.stage

        hook: None | str | Unset
        if isinstance(self.hook, Unset):
            hook = UNSET
        else:
            hook = self.hook

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["class"] = class_
        field_dict["code"] = code
        field_dict["stage"] = stage
        if not isinstance(hook, Unset):
            field_dict["hook"] = hook

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitReason.from_dict requires a mapping")
        d = dict(src_dict)
        class_ = d.pop("class")
        if not isinstance(class_, str):
            raise TypeError("Expected a string for class")

        code = d.pop("code")
        if not isinstance(code, str):
            raise TypeError("Expected a string for code")

        stage = _parse_stage(d.pop("stage"))

        hook = _parse_hook(d.pop("hook", UNSET))

        if cls is UnitReason:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_reason = cls(
                class_,
                code,
                stage,
                hook,
            )
        else:
            unit_reason = cls(
                class_=class_,
                code=code,
                stage=stage,
                hook=hook,
            )

        if d or cls is not UnitReason:
            unit_reason.additional_properties = d
        return unit_reason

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
