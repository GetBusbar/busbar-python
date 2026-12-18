from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.hook_attachment import HookAttachment
    from ..models.hook_health_view import HookHealthView
    from ..models.hook_transport_view import HookTransportView


T = TypeVar("T", bound="HookView")


def _parse_on_empty(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for on_empty")
    return cast("None | str", data)


def _parse_health(data: object) -> HookHealthView | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "name" in data
            and "transport" in data
            and "reachable" in data
            and "detail" in data
        ):
            health_type_0 = HookHealthView.from_dict(data)

            return health_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for health") from _last_err
    raise ValueError("Invalid value for health")


@_attrs_define(repr=False)
class HookView:
    """A hook definition in the registry read (`GET /api/v1/admin/hooks`, `GET /api/v1/admin/hooks/{name}`): the
    plugin catalog read. Projects the DEFINITION (kind, transport, grants, ordering, stage), never a
    secret, INCLUDING the `settings:` bag, which is projected as KEY NAMES only (see
    [`HookView::settings_keys`]). `global` reports whether the hook fires on EVERY request. There is
    no `global_hooks:` config key to write: 1.5.3 deleted it, and a hook is now DEFINED once in the
    top-level `hooks:` named map (its `module:` naming the `kind: hook` plugin that backs it) and
    ATTACHED by bare name, at the reserved all-member-sets key `<root term>.hooks:` of a plane's
    declared root section, which is what makes it global, or at one member set's own `hooks:` list.
    On THIS API the same hook is written with `global: true`; the wire and the config file are
    deliberately different surfaces. Live connection status (`health`) is a separate endpoint.
    Additive-only.

    `groups:` and `phase:` are the config-file SELECTION axes (which callers, which pipeline stages),
    and this view used to omit both. That was not a decision to keep them file-only: both are
    WRITABLE over this API (`POST`/`PUT /hooks` deserialize `config::HookCfg` verbatim, which is the
    documented "paste a `hooks:` entry" contract), so omitting them made a field an operator can set
    through the API one they could not read back through it. `groups` and the stage pair
    (`phase` + `fires_at`) close that.

        Attributes:
            attachments (list[HookAttachment]): Hook attach points (§8): every list this hook is attached to, with its place
                in the list.
                `instance` is the plane instance for a plane-section attach point, else null.
            default (bool): Whether this hook replaces the default ordering hook for member sets with no named base.
            fires_at (list[str]): The effective stage set in pipeline order, computed by the runtime firing predicate.
            global_ (bool): Whether this hook fires on every request (globally wired).
            groups (list[str]): The `groups:` CALLER SCOPE exactly as configured: the caller groups this hook fires for,
                empty meaning ALL callers (unscoped). The other half of "when does this hook run", and the
                same writable-but-unreadable gap `phase` had.
            kind (str): `"tap"` (fire-and-forget) or `"gate"` (fire-and-wait).
            name (str):
            on_empty (None | str): Configured empty-intersection fallback: `"weighted"` | `"reject"` | `"first"`.
                `null` preserves an omitted override, whose runtime default is fail-closed.
            on_error (str): Gate fallback on timeout/error, a CLOSED, unambiguous string union: one of the
                reserved terminals (`"weighted"` | `"reject"` | `"first"` | `"nothing"`) or the NAME of the
                fallback hook the chain continues through. Unambiguous by construction: the terminal words
                are ILLEGAL hook names on every write path (`config::RESERVED_HOOK_NAMES`), so a value in
                the terminal set is always a terminal and anything else is always a hook reference.
            phase (list[str]): The canonical configured stage list. Empty selects the fixed core stages.
            priority (int): Rewrite/reject ordering key (transform-chain order + reject tie-break).
            prompt (str): Prompt access grant: `"no"` | `"ro"` | `"rw"`.
            settings_keys (list[str]): The KEY NAMES of the hook's opaque settings bag, sorted, WITHOUT their values, the
                same
                redacted projection [`NamedDefView::settings_keys`] carries, produced by the same helper.

                This used to be the bag itself, under a doc comment claiming hook settings are "never a
                secret by contract". That claim was retracted for `NamedDefView` and it is no more true here:
                a hook's settings bag is a `SecretRef` carrier by design (resolved before the native hook opens),
                and `config::secret::resolve_settings` forwards a
                non-object bag verbatim, so a literal credential is fully supported too. `GET /hooks` and
                `GET /hooks/{name}` serve this at READ-ONLY admin scope. The values are readable only where
                they are writable: the config file and the config overlay.
            signals (list[str]): Requested signal catalog names, in configured order.
            timeout_ms (int): Gate decision deadline in milliseconds.
            transport (HookTransportView): The transport half of a `HookView`. As of 1.5.0 a hook is EITHER a compiled-in
                kind (no
                transport at all) or a signed `kind: hook` dlopen'd plugin (`target` = the plugin NAME, not a
                socket path or URL); the retired 1.4.x socket/webhook sidecar transports are gone.
            user (str): Caller-identity access grant: `"no"` | `"ro"`.
            health (HookHealthView | None | Unset): `GET /hooks?include=health`: this hook's `GET /hooks/{name}/health`
                body. Absent unless asked.
            status (Any | Unset): `GET /hooks?include=status`: this hook's `GET /hooks/{name}/status` body. Absent unless
                asked.
    """

    attachments: list[HookAttachment]

    default: bool | Unset

    fires_at: list[str] | Unset

    global_: bool

    groups: list[str] | Unset

    kind: str

    name: str

    on_empty: None | str | Unset

    on_error: str

    phase: list[str] | Unset

    priority: int

    prompt: str

    settings_keys: list[str]

    signals: list[str] | Unset

    timeout_ms: int

    transport: HookTransportView

    user: str

    health: HookHealthView | None | Unset = UNSET

    status: Any | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.priority, int) or isinstance(self.priority, bool):
            raise TypeError("Expected an integer for priority")
        if self.priority < 0:
            raise ValueError("priority must be >= 0")
        if self.priority > 65535:
            raise ValueError("priority must be <= 65535")
        if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
            raise TypeError("Expected an integer for timeout_ms")
        if self.timeout_ms < 0:
            raise ValueError("timeout_ms must be >= 0")
        if self.timeout_ms > 18446744073709551615:
            raise ValueError("timeout_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        attachments = [attachments_item_data.to_dict() for attachments_item_data in self.attachments]

        if isinstance(self.default, Unset):
            default = UNSET
        else:
            default = self.default

        if isinstance(self.fires_at, Unset):
            fires_at = UNSET
        else:
            fires_at = self.fires_at

        global_ = self.global_

        if isinstance(self.groups, Unset):
            groups = UNSET
        else:
            groups = self.groups

        kind = self.kind

        name = self.name

        if isinstance(self.on_empty, Unset):
            on_empty = UNSET
        else:
            on_empty: None | str
            on_empty = self.on_empty

        on_error = self.on_error

        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        if not isinstance(self.priority, int) or isinstance(self.priority, bool):
            raise TypeError("Expected an integer for priority")
        if self.priority < 0:
            raise ValueError("priority must be >= 0")
        if self.priority > 65535:
            raise ValueError("priority must be <= 65535")
        priority = self.priority

        prompt = self.prompt

        settings_keys = self.settings_keys

        if isinstance(self.signals, Unset):
            signals = UNSET
        else:
            signals = self.signals

        if not isinstance(self.timeout_ms, int) or isinstance(self.timeout_ms, bool):
            raise TypeError("Expected an integer for timeout_ms")
        if self.timeout_ms < 0:
            raise ValueError("timeout_ms must be >= 0")
        if self.timeout_ms > 18446744073709551615:
            raise ValueError("timeout_ms must be <= 18446744073709551615")
        timeout_ms = self.timeout_ms

        transport = self.transport.to_dict()

        user = self.user

        health: dict[str, Any] | None | Unset
        if isinstance(self.health, Unset):
            health = UNSET
        elif isinstance(self.health, HookHealthView):
            health = self.health.to_dict()
        else:
            health = self.health

        status = self.status

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["attachments"] = attachments
        field_dict["global"] = global_
        field_dict["kind"] = kind
        field_dict["name"] = name
        field_dict["on_error"] = on_error
        field_dict["priority"] = priority
        field_dict["prompt"] = prompt
        field_dict["settings_keys"] = settings_keys
        field_dict["timeout_ms"] = timeout_ms
        field_dict["transport"] = transport
        field_dict["user"] = user
        if not isinstance(default, Unset):
            field_dict["default"] = default
        if not isinstance(fires_at, Unset):
            field_dict["fires_at"] = fires_at
        if not isinstance(groups, Unset):
            field_dict["groups"] = groups
        if not isinstance(on_empty, Unset):
            field_dict["on_empty"] = on_empty
        if not isinstance(phase, Unset):
            field_dict["phase"] = phase
        if not isinstance(signals, Unset):
            field_dict["signals"] = signals
        if not isinstance(health, Unset):
            field_dict["health"] = health
        if not isinstance(status, Unset):
            field_dict["status"] = status

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookView.from_dict requires a mapping")
        d = dict(src_dict)
        _attachments = d.pop("attachments")
        if not isinstance(_attachments, list):
            raise TypeError("Expected a list for attachments")
        attachments = [HookAttachment.from_dict(attachments_item_data) for attachments_item_data in _attachments]

        if "default" not in d:
            default = UNSET
        else:
            default = d.pop("default")
        if default is not UNSET and (not isinstance(default, bool)):
            raise TypeError("Expected a boolean for default")

        if "fires_at" not in d:
            fires_at = UNSET
        else:
            _fires_at = d.pop("fires_at")
            if not isinstance(_fires_at, list):
                raise TypeError("Expected a list for fires_at")
            if not all(isinstance(item, str) for item in _fires_at):
                raise TypeError("Invalid list element for fires_at")
            fires_at = cast("list[str]", _fires_at)

        global_ = d.pop("global")
        if not isinstance(global_, bool):
            raise TypeError("Expected a boolean for global")

        if "groups" not in d:
            groups = UNSET
        else:
            _groups = d.pop("groups")
            if not isinstance(_groups, list):
                raise TypeError("Expected a list for groups")
            if not all(isinstance(item, str) for item in _groups):
                raise TypeError("Invalid list element for groups")
            groups = cast("list[str]", _groups)

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        if "on_empty" not in d:
            on_empty = UNSET
        else:
            on_empty = _parse_on_empty(d.pop("on_empty"))

        on_error = d.pop("on_error")
        if not isinstance(on_error, str):
            raise TypeError("Expected a string for on_error")

        if "phase" not in d:
            phase = UNSET
        else:
            _phase = d.pop("phase")
            if not isinstance(_phase, list):
                raise TypeError("Expected a list for phase")
            if not all(isinstance(item, str) for item in _phase):
                raise TypeError("Invalid list element for phase")
            phase = cast("list[str]", _phase)

        priority = d.pop("priority")
        if not isinstance(priority, int) or isinstance(priority, bool):
            raise TypeError("Expected an integer for priority")
        if priority < 0:
            raise ValueError("priority must be >= 0")
        if priority > 65535:
            raise ValueError("priority must be <= 65535")

        prompt = d.pop("prompt")
        if not isinstance(prompt, str):
            raise TypeError("Expected a string for prompt")

        _settings_keys = d.pop("settings_keys")
        if not isinstance(_settings_keys, list):
            raise TypeError("Expected a list for settings_keys")
        if not all(isinstance(item, str) for item in _settings_keys):
            raise TypeError("Invalid list element for settings_keys")
        settings_keys = cast("list[str]", _settings_keys)

        if "signals" not in d:
            signals = UNSET
        else:
            _signals = d.pop("signals")
            if not isinstance(_signals, list):
                raise TypeError("Expected a list for signals")
            if not all(isinstance(item, str) for item in _signals):
                raise TypeError("Invalid list element for signals")
            signals = cast("list[str]", _signals)

        timeout_ms = d.pop("timeout_ms")
        if not isinstance(timeout_ms, int) or isinstance(timeout_ms, bool):
            raise TypeError("Expected an integer for timeout_ms")
        if timeout_ms < 0:
            raise ValueError("timeout_ms must be >= 0")
        if timeout_ms > 18446744073709551615:
            raise ValueError("timeout_ms must be <= 18446744073709551615")

        transport = HookTransportView.from_dict(d.pop("transport"))

        user = d.pop("user")
        if not isinstance(user, str):
            raise TypeError("Expected a string for user")

        health = _parse_health(d.pop("health", UNSET))

        status = d.pop("status", UNSET)

        if cls is HookView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_view = cls(
                attachments,
                default,
                fires_at,
                global_,
                groups,
                kind,
                name,
                on_empty,
                on_error,
                phase,
                priority,
                prompt,
                settings_keys,
                signals,
                timeout_ms,
                transport,
                user,
                health,
                status,
            )
        else:
            hook_view = cls(
                attachments=attachments,
                default=default,
                fires_at=fires_at,
                global_=global_,
                groups=groups,
                kind=kind,
                name=name,
                on_empty=on_empty,
                on_error=on_error,
                phase=phase,
                priority=priority,
                prompt=prompt,
                settings_keys=settings_keys,
                signals=signals,
                timeout_ms=timeout_ms,
                transport=transport,
                user=user,
                health=health,
                status=status,
            )

        if d or cls is not HookView:
            hook_view.additional_properties = d
        return hook_view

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
from ..models.hook_attachment import HookAttachment
from ..models.hook_health_view import HookHealthView
from ..models.hook_transport_view import HookTransportView
