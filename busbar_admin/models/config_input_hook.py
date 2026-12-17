from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.config_input_hook_kind import ConfigInputHookKind
from ..models.config_input_hook_on_empty_type_0 import ConfigInputHookOnEmptyType0
from ..models.config_input_hook_phase_item import ConfigInputHookPhaseItem
from ..models.config_input_hook_prompt import ConfigInputHookPrompt
from ..models.config_input_hook_signals_item import ConfigInputHookSignalsItem
from ..models.config_input_hook_user import ConfigInputHookUser
from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_input_hook_settings import ConfigInputHookSettings


T = TypeVar("T", bound="ConfigInputHook")


def _parse_on_empty(data: object) -> ConfigInputHookOnEmptyType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, str):
            on_empty_type_0 = ConfigInputHookOnEmptyType0(data)

            return on_empty_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for on_empty") from _last_err
    raise ValueError("Invalid value for on_empty")


def _parse_output_window_bytes(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for output_window_bytes")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class ConfigInputHook:
    """Admin hook POST/PUT input. module and phase are the canonical names; use phase:[stage] for a single stage. This
    differs from the deploy HookDefinition wrapper. Settings may contain hidden values and must never be reconstructed
    from HookView.

        Attributes:
            kind (ConfigInputHookKind):
            module (str):
            default (bool | Unset):  Default: False.
            global_ (bool | Unset):  Default: False.
            groups (list[str] | Unset):
            on_empty (ConfigInputHookOnEmptyType0 | None | Unset):
            on_error (str | Unset): Gate failure posture. Absent: reject for a prompt: rw hook (a rewrite must not fail
                open), nothing for every other grant.
            output_window_bytes (int | None | Unset):
            phase (list[ConfigInputHookPhaseItem] | Unset):
            priority (int | Unset):  Default: 0.
            prompt (ConfigInputHookPrompt | Unset):  Default: ConfigInputHookPrompt.NO.
            settings (ConfigInputHookSettings | Unset):
            signals (list[ConfigInputHookSignalsItem] | Unset): Signals the hook asks for. Retired (hook 2.0 sends them to
                no hook): `request_message_count`, `request_system_chars`, `response_units_out`; a config that still names one
                loads with a warning and the name is dropped.
            timeout_ms (int | Unset):  Default: 1.
            user (ConfigInputHookUser | Unset):  Default: ConfigInputHookUser.NO.
    """

    kind: ConfigInputHookKind

    module: str

    default: bool | Unset = False

    global_: bool | Unset = False

    groups: list[str] | Unset = UNSET

    on_empty: ConfigInputHookOnEmptyType0 | None | Unset = UNSET

    on_error: str | Unset = UNSET

    output_window_bytes: int | None | Unset = UNSET

    phase: list[ConfigInputHookPhaseItem] | Unset = UNSET

    priority: int | Unset = 0

    prompt: ConfigInputHookPrompt | Unset = ConfigInputHookPrompt.NO

    settings: ConfigInputHookSettings | Unset = UNSET

    signals: list[ConfigInputHookSignalsItem] | Unset = UNSET

    timeout_ms: int | Unset = 1

    user: ConfigInputHookUser | Unset = ConfigInputHookUser.NO

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.output_window_bytes, Unset) and self.output_window_bytes is not None:
            if not isinstance(self.output_window_bytes, int) or isinstance(self.output_window_bytes, bool):
                raise TypeError("Expected an integer for output_window_bytes")
            if self.output_window_bytes < 0:
                raise ValueError("output_window_bytes must be >= 0")
            if self.output_window_bytes > 18446744073709551615:
                raise ValueError("output_window_bytes must be <= 18446744073709551615")
        if not isinstance(self.priority, Unset):
            if not isinstance(self.priority, int) or isinstance(self.priority, bool):
                raise TypeError("Expected an integer for priority")
            if self.priority < 0:
                raise ValueError("priority must be >= 0")
            if self.priority > 65535:
                raise ValueError("priority must be <= 65535")
        if not isinstance(self.timeout_ms, Unset):
            if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if self.timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if self.timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        module = self.module

        default = self.default

        global_ = self.global_

        groups: list[str] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = self.groups

        on_empty: None | str | Unset
        if isinstance(self.on_empty, Unset):
            on_empty = UNSET
        elif isinstance(self.on_empty, ConfigInputHookOnEmptyType0):
            on_empty = self.on_empty.value
        else:
            on_empty = self.on_empty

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

        if not isinstance(self.priority, Unset):
            if not isinstance(self.priority, int) or isinstance(self.priority, bool):
                raise TypeError("Expected an integer for priority")
            if self.priority < 0:
                raise ValueError("priority must be >= 0")
            if self.priority > 65535:
                raise ValueError("priority must be <= 65535")
        priority = self.priority

        prompt: str | Unset = UNSET
        if not isinstance(self.prompt, Unset):
            prompt = self.prompt.value

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        signals: list[str] | Unset = UNSET
        if not isinstance(self.signals, Unset):
            signals = []
            for signals_item_data in self.signals:
                signals_item = signals_item_data.value
                signals.append(signals_item)

        if not isinstance(self.timeout_ms, Unset):
            if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if self.timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if self.timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")
        timeout_ms = self.timeout_ms

        user: str | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.value

        field_dict: dict[str, Any] = {
            "kind": kind,
            "module": module,
        }
        if not isinstance(default, Unset):
            field_dict["default"] = default
        if not isinstance(global_, Unset):
            field_dict["global"] = global_
        if not isinstance(groups, Unset):
            field_dict["groups"] = groups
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
        if not isinstance(signals, Unset):
            field_dict["signals"] = signals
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
            raise TypeError("ConfigInputHook.from_dict requires a mapping")
        d = dict(src_dict)
        kind = ConfigInputHookKind(d.pop("kind"))

        module = d.pop("module")
        if not isinstance(module, str):
            raise TypeError("Expected a string for module")

        default = d.pop("default", UNSET)
        if not isinstance(default, Unset) and (not isinstance(default, bool)):
            raise TypeError("Expected a boolean for default")

        global_ = d.pop("global", UNSET)
        if not isinstance(global_, Unset) and (not isinstance(global_, bool)):
            raise TypeError("Expected a boolean for global")

        _groups = d.pop("groups", UNSET)
        groups: list[str] | Unset = UNSET
        if _groups is not UNSET:
            if not isinstance(_groups, list):
                raise TypeError("Expected a list for groups")
            if not all(isinstance(item, str) for item in _groups):
                raise TypeError("Invalid list element for groups")
            groups = cast("list[str]", _groups)

        on_empty = _parse_on_empty(d.pop("on_empty", UNSET))

        on_error = d.pop("on_error", UNSET)
        if not isinstance(on_error, Unset) and (not isinstance(on_error, str)):
            raise TypeError("Expected a string for on_error")

        output_window_bytes = _parse_output_window_bytes(d.pop("output_window_bytes", UNSET))

        if not isinstance(output_window_bytes, Unset) and output_window_bytes is not None:
            if not isinstance(output_window_bytes, int) or isinstance(output_window_bytes, bool):
                raise TypeError("Expected an integer for output_window_bytes")
            if output_window_bytes < 0:
                raise ValueError("output_window_bytes must be >= 0")
            if output_window_bytes > 18446744073709551615:
                raise ValueError("output_window_bytes must be <= 18446744073709551615")

        _phase = d.pop("phase", UNSET)
        phase: list[ConfigInputHookPhaseItem] | Unset = UNSET
        if _phase is not UNSET:
            if not isinstance(_phase, list):
                raise TypeError("Expected a list for phase")
            phase = [ConfigInputHookPhaseItem(phase_item_data) for phase_item_data in _phase]

        priority = d.pop("priority", UNSET)
        if not isinstance(priority, Unset):
            if not isinstance(priority, int) or isinstance(priority, bool):
                raise TypeError("Expected an integer for priority")
            if priority < 0:
                raise ValueError("priority must be >= 0")
            if priority > 65535:
                raise ValueError("priority must be <= 65535")

        _prompt = d.pop("prompt", UNSET)
        prompt: ConfigInputHookPrompt | Unset
        if isinstance(_prompt, Unset):
            prompt = UNSET
        else:
            prompt = ConfigInputHookPrompt(_prompt)

        _settings = d.pop("settings", UNSET)
        settings: ConfigInputHookSettings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = ConfigInputHookSettings.from_dict(_settings)

        _signals = d.pop("signals", UNSET)
        signals: list[ConfigInputHookSignalsItem] | Unset = UNSET
        if _signals is not UNSET:
            if not isinstance(_signals, list):
                raise TypeError("Expected a list for signals")
            signals = [ConfigInputHookSignalsItem(signals_item_data) for signals_item_data in _signals]

        timeout_ms = d.pop("timeout_ms", UNSET)
        if not isinstance(timeout_ms, Unset):
            if not isinstance(timeout_ms, int) or isinstance(timeout_ms, bool):
                raise TypeError("Expected an integer for timeout_ms")
            if timeout_ms < 0:
                raise ValueError("timeout_ms must be >= 0")
            if timeout_ms > 18446744073709551615:
                raise ValueError("timeout_ms must be <= 18446744073709551615")

        _user = d.pop("user", UNSET)
        user: ConfigInputHookUser | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = ConfigInputHookUser(_user)

        if d:
            raise ValueError("Unexpected fields for ConfigInputHook")
        if cls is ConfigInputHook:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_input_hook = cls(
                kind,
                module,
                default,
                global_,
                groups,
                on_empty,
                on_error,
                output_window_bytes,
                phase,
                priority,
                prompt,
                settings,
                signals,
                timeout_ms,
                user,
            )
        else:
            config_input_hook = cls(
                kind=kind,
                module=module,
                default=default,
                global_=global_,
                groups=groups,
                on_empty=on_empty,
                on_error=on_error,
                output_window_bytes=output_window_bytes,
                phase=phase,
                priority=priority,
                prompt=prompt,
                settings=settings,
                signals=signals,
                timeout_ms=timeout_ms,
                user=user,
            )

        return config_input_hook


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_input_hook_settings import ConfigInputHookSettings
