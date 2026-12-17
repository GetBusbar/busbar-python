from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.config_input_hook_definition_kind_type_0 import ConfigInputHookDefinitionKindType0
from ..models.config_input_hook_definition_on_empty_type_0 import ConfigInputHookDefinitionOnEmptyType0
from ..models.config_input_hook_definition_on_error_type_0_type_0 import ConfigInputHookDefinitionOnErrorType0Type0
from ..models.config_input_hook_definition_phase_item import ConfigInputHookDefinitionPhaseItem
from ..models.config_input_hook_definition_prompt_type_0 import ConfigInputHookDefinitionPromptType0
from ..models.config_input_hook_definition_user_type_0 import ConfigInputHookDefinitionUserType0
from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_input_hook_definition_on_error_type_0_type_1 import ConfigInputHookDefinitionOnErrorType0Type1
    from ..models.config_input_hook_definition_settings import ConfigInputHookDefinitionSettings


T = TypeVar("T", bound="ConfigInputHookDefinition")


def _parse_kind(data: object) -> ConfigInputHookDefinitionKindType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            kind_type_0 = ConfigInputHookDefinitionKindType0(data)

            return kind_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for kind") from _last_err
    raise ValueError("Invalid value for kind")


def _parse_on_empty(data: object) -> ConfigInputHookDefinitionOnEmptyType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            on_empty_type_0 = ConfigInputHookDefinitionOnEmptyType0(data)

            return on_empty_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for on_empty") from _last_err
    raise ValueError("Invalid value for on_empty")


def _parse_on_error(
    data: object,
) -> ConfigInputHookDefinitionOnErrorType0Type0 | ConfigInputHookDefinitionOnErrorType0Type1 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            on_error_type_0_type_0 = ConfigInputHookDefinitionOnErrorType0Type0(data)

            return on_error_type_0_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "hook" in data:
            on_error_type_0_type_1 = ConfigInputHookDefinitionOnErrorType0Type1.from_dict(data)

            return on_error_type_0_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for on_error") from _last_err
    raise ValueError("Invalid value for on_error")


def _parse_output_window_bytes(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for output_window_bytes")
    return cast("int | None | Unset", data)


def _parse_priority(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for priority")
    return cast("int | None | Unset", data)


def _parse_prompt(data: object) -> ConfigInputHookDefinitionPromptType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            prompt_type_0 = ConfigInputHookDefinitionPromptType0(data)

            return prompt_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for prompt") from _last_err
    raise ValueError("Invalid value for prompt")


def _parse_timeout_ms(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for timeout_ms")
    return cast("int | None | Unset", data)


def _parse_user(data: object) -> ConfigInputHookDefinitionUserType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            user_type_0 = ConfigInputHookDefinitionUserType0(data)

            return user_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for user") from _last_err
    raise ValueError("Invalid value for user")


@_attrs_define(repr=False)
class ConfigInputHookDefinition:
    """Actual top-level hooks named-definition input (HookDefCfg). Admin POST/PUT consumes Hook instead. default, signals
    and global are accepted by admin writes, not by this deploy wrapper.

        Attributes:
            module (str):
            groups (list[str] | Unset):
            kind (ConfigInputHookDefinitionKindType0 | None | Unset):
            on_empty (ConfigInputHookDefinitionOnEmptyType0 | None | Unset):
            on_error (ConfigInputHookDefinitionOnErrorType0Type0 | ConfigInputHookDefinitionOnErrorType0Type1 | None |
                Unset):
            output_window_bytes (int | None | Unset):
            phase (list[ConfigInputHookDefinitionPhaseItem] | Unset):
            priority (int | None | Unset):
            prompt (ConfigInputHookDefinitionPromptType0 | None | Unset):
            settings (ConfigInputHookDefinitionSettings | Unset):
            timeout_ms (int | None | Unset):
            user (ConfigInputHookDefinitionUserType0 | None | Unset):
    """

    module: str

    groups: list[str] | Unset = UNSET

    kind: ConfigInputHookDefinitionKindType0 | None | Unset = UNSET

    on_empty: ConfigInputHookDefinitionOnEmptyType0 | None | Unset = UNSET

    on_error: ConfigInputHookDefinitionOnErrorType0Type0 | ConfigInputHookDefinitionOnErrorType0Type1 | None | Unset = (
        UNSET
    )

    output_window_bytes: int | None | Unset = UNSET

    phase: list[ConfigInputHookDefinitionPhaseItem] | Unset = UNSET

    priority: int | None | Unset = UNSET

    prompt: ConfigInputHookDefinitionPromptType0 | None | Unset = UNSET

    settings: ConfigInputHookDefinitionSettings | Unset = UNSET

    timeout_ms: int | None | Unset = UNSET

    user: ConfigInputHookDefinitionUserType0 | None | Unset = UNSET

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.output_window_bytes, Unset) and self.output_window_bytes is not None:
            if not isinstance(self.output_window_bytes, int) or isinstance(self.output_window_bytes, bool):
                raise TypeError("Expected an integer for output_window_bytes")
            if self.output_window_bytes < 0:
                raise ValueError("output_window_bytes must be >= 0")
            if self.output_window_bytes > 18446744073709551615:
                raise ValueError("output_window_bytes must be <= 18446744073709551615")
        if not isinstance(self.priority, Unset) and self.priority is not None:
            if not isinstance(self.priority, int) or isinstance(self.priority, bool):
                raise TypeError("Expected an integer for priority")
            if self.priority < 0:
                raise ValueError("priority must be >= 0")
            if self.priority > 65535:
                raise ValueError("priority must be <= 65535")
        if not isinstance(self.timeout_ms, Unset) and self.timeout_ms is not None:
            if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if self.timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if self.timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        module = self.module

        groups: list[str] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = self.groups

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        elif isinstance(self.kind, ConfigInputHookDefinitionKindType0):
            kind = self.kind.value
        else:
            kind = self.kind

        on_empty: None | str | Unset
        if isinstance(self.on_empty, Unset):
            on_empty = UNSET
        elif isinstance(self.on_empty, ConfigInputHookDefinitionOnEmptyType0):
            on_empty = self.on_empty.value
        else:
            on_empty = self.on_empty

        on_error: dict[str, Any] | None | str | Unset
        if isinstance(self.on_error, Unset):
            on_error = UNSET
        elif isinstance(self.on_error, ConfigInputHookDefinitionOnErrorType0Type0):
            on_error = self.on_error.value
        elif isinstance(self.on_error, ConfigInputHookDefinitionOnErrorType0Type1):
            on_error = self.on_error.to_dict()
        else:
            on_error = self.on_error

        if not isinstance(self.output_window_bytes, Unset) and self.output_window_bytes is not None:
            if not isinstance(self.output_window_bytes, int) or isinstance(self.output_window_bytes, bool):
                raise TypeError("Expected an integer for output_window_bytes")
            if self.output_window_bytes < 0:
                raise ValueError("output_window_bytes must be >= 0")
            if self.output_window_bytes > 18446744073709551615:
                raise ValueError("output_window_bytes must be <= 18446744073709551615")
        output_window_bytes: int | None | Unset
        if isinstance(self.output_window_bytes, Unset):
            output_window_bytes = UNSET
        else:
            output_window_bytes = self.output_window_bytes

        phase: list[str] | Unset = UNSET
        if not isinstance(self.phase, Unset):
            phase = []
            for phase_item_data in self.phase:
                phase_item = phase_item_data.value
                phase.append(phase_item)

        if not isinstance(self.priority, Unset) and self.priority is not None:
            if not isinstance(self.priority, int) or isinstance(self.priority, bool):
                raise TypeError("Expected an integer for priority")
            if self.priority < 0:
                raise ValueError("priority must be >= 0")
            if self.priority > 65535:
                raise ValueError("priority must be <= 65535")
        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        prompt: None | str | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        elif isinstance(self.prompt, ConfigInputHookDefinitionPromptType0):
            prompt = self.prompt.value
        else:
            prompt = self.prompt

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        if not isinstance(self.timeout_ms, Unset) and self.timeout_ms is not None:
            if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if self.timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if self.timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")
        timeout_ms: int | None | Unset
        if isinstance(self.timeout_ms, Unset):
            timeout_ms = UNSET
        else:
            timeout_ms = self.timeout_ms

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        elif isinstance(self.user, ConfigInputHookDefinitionUserType0):
            user = self.user.value
        else:
            user = self.user

        field_dict: dict[str, Any] = {
            "module": module,
        }
        if not isinstance(groups, Unset):
            field_dict["groups"] = groups
        if not isinstance(kind, Unset):
            field_dict["kind"] = kind
        if not isinstance(on_empty, Unset):
            field_dict["on_empty"] = on_empty
        if not isinstance(on_error, Unset):
            field_dict["on_error"] = on_error
        if not isinstance(output_window_bytes, Unset):
            field_dict["output_window_bytes"] = output_window_bytes
        if not isinstance(phase, Unset):
            field_dict["phase"] = phase
        if not isinstance(priority, Unset):
            field_dict["priority"] = priority
        if not isinstance(prompt, Unset):
            field_dict["prompt"] = prompt
        if not isinstance(settings, Unset):
            field_dict["settings"] = settings
        if not isinstance(timeout_ms, Unset):
            field_dict["timeout_ms"] = timeout_ms
        if not isinstance(user, Unset):
            field_dict["user"] = user

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigInputHookDefinition.from_dict requires a mapping")
        d = dict(src_dict)
        module = d.pop("module")
        if not isinstance(module, str):
            raise TypeError("Expected a string for module")

        _groups = d.pop("groups", UNSET)
        groups: list[str] | Unset = UNSET
        if _groups is not UNSET:
            if not isinstance(_groups, list):
                raise TypeError("Expected a list for groups")
            if not all(isinstance(item, str) for item in _groups):
                raise TypeError("Invalid list element for groups")
            groups = cast("list[str]", _groups)

        kind = _parse_kind(d.pop("kind", UNSET))

        on_empty = _parse_on_empty(d.pop("on_empty", UNSET))

        on_error = _parse_on_error(d.pop("on_error", UNSET))

        output_window_bytes = _parse_output_window_bytes(d.pop("output_window_bytes", UNSET))

        if not isinstance(output_window_bytes, Unset) and output_window_bytes is not None:
            if not isinstance(output_window_bytes, int) or isinstance(output_window_bytes, bool):
                raise TypeError("Expected an integer for output_window_bytes")
            if output_window_bytes < 0:
                raise ValueError("output_window_bytes must be >= 0")
            if output_window_bytes > 18446744073709551615:
                raise ValueError("output_window_bytes must be <= 18446744073709551615")

        _phase = d.pop("phase", UNSET)
        phase: list[ConfigInputHookDefinitionPhaseItem] | Unset = UNSET
        if _phase is not UNSET:
            if not isinstance(_phase, list):
                raise TypeError("Expected a list for phase")
            phase = [ConfigInputHookDefinitionPhaseItem(phase_item_data) for phase_item_data in _phase]

        priority = _parse_priority(d.pop("priority", UNSET))

        if not isinstance(priority, Unset) and priority is not None:
            if not isinstance(priority, int) or isinstance(priority, bool):
                raise TypeError("Expected an integer for priority")
            if priority < 0:
                raise ValueError("priority must be >= 0")
            if priority > 65535:
                raise ValueError("priority must be <= 65535")

        prompt = _parse_prompt(d.pop("prompt", UNSET))

        _settings = d.pop("settings", UNSET)
        settings: ConfigInputHookDefinitionSettings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = ConfigInputHookDefinitionSettings.from_dict(_settings)

        timeout_ms = _parse_timeout_ms(d.pop("timeout_ms", UNSET))

        if not isinstance(timeout_ms, Unset) and timeout_ms is not None:
            if not isinstance(timeout_ms, int) or isinstance(timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")

        user = _parse_user(d.pop("user", UNSET))

        if d:
            raise ValueError("Unexpected fields for ConfigInputHookDefinition")
        if cls is ConfigInputHookDefinition:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_hook_definition = cls(
                module,
                groups,
                kind,
                on_empty,
                on_error,
                output_window_bytes,
                phase,
                priority,
                prompt,
                settings,
                timeout_ms,
                user,
            )
        else:
            config_input_hook_definition = cls(
                module=module,
                groups=groups,
                kind=kind,
                on_empty=on_empty,
                on_error=on_error,
                output_window_bytes=output_window_bytes,
                phase=phase,
                priority=priority,
                prompt=prompt,
                settings=settings,
                timeout_ms=timeout_ms,
                user=user,
            )

        return config_input_hook_definition


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_input_hook_definition_on_error_type_0_type_1 import ConfigInputHookDefinitionOnErrorType0Type1
from ..models.config_input_hook_definition_settings import ConfigInputHookDefinitionSettings
