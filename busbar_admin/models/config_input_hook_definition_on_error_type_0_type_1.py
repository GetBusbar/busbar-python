from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import to_standard_json

T = TypeVar("T", bound="ConfigInputHookDefinitionOnErrorType0Type1")


def _validate_hook(value: Any) -> None:
    if not isinstance(value, str):
        raise TypeError("Expected a string for hook")
    if re.search("\\S", value) is None:
        raise ValueError("Invalid value for hook")


@_attrs_define(repr=False)
class ConfigInputHookDefinitionOnErrorType0Type1:
    """
    Attributes:
        hook (str):
    """

    hook: str

    def __attrs_post_init__(self) -> None:
        _validate_hook(self.hook)

    def to_dict(self) -> dict[str, Any]:
        _validate_hook(self.hook)
        hook = self.hook

        field_dict: dict[str, Any] = {
            "hook": hook,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputHookDefinitionOnErrorType0Type1.from_dict requires a mapping")
        d = dict(src_dict)
        hook = d.pop("hook")
        if not isinstance(hook, str):
            raise TypeError("Expected a string for hook")

        if d:
            raise ValueError("Unexpected fields for ConfigInputHookDefinitionOnErrorType0Type1")
        config_input_hook_definition_on_error_type_0_type_1 = cls(
            hook=hook,
        )

        return config_input_hook_definition_on_error_type_0_type_1
