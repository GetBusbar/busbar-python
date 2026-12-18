from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.hook_desired_status import HookDesiredStatus
    from ..models.hook_reported_status import HookReportedStatus


T = TypeVar("T", bound="HookStatusView")


def _parse_drift(data: object) -> bool | None:
    if data is None:
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for drift")
    return cast("bool | None", data)


def _parse_reported(data: object) -> HookReportedStatus | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "settings_keys" in data and "settings_version" in data:
            reported_type_0 = HookReportedStatus.from_dict(data)

            return reported_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for reported") from _last_err
    raise ValueError("Invalid value for reported")


def _parse_note(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for note")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class HookStatusView:
    """`GET /hooks/{name}/status` returns the hook's desired settings metadata and recorded metrics.
    Native hooks do not echo running settings. `reported` and `drift` are null, `drift_keys` is
    empty, and `note` explains the unavailable settings.

        Attributes:
            as_of (int):
            desired (HookDesiredStatus): The DESIRED settings side of `hooks/{name}/status`: busbar's registry copy of the
                hook's settings
                (KEY NAMES only, see [`super::HookView::settings_keys`]) and their version.
            drift (bool | None):
            drift_keys (list[str]): Always empty because running settings are unavailable.
            metrics (list[Any]): Validated + bounded self-reported metrics; each entry carries `{name, type, value}` and,
                when
                the hook sent them, optional `labels`/`quantiles`/`estimated`/`ci_low`/`ci_high`/`help`/
                `label`/`unit`/`viz`/`max` members.

                schemars' blanket `JsonSchema` impl for
                `serde_json::Value` renders as the JSON-Schema-2020-12 boolean `true` (`schemars-1.2.1`'s
                `json_schema_impls/serdejson.rs`), which is legal 2020-12 but, nested here as this array's
                `items`, is a boolean SUB-schema, and `kin-openapi` (the parser under `oapi-codegen`, which
                every published SDK generates through) cannot represent one at all: the parse aborts, taking
                out Python/TS/Go SDK regeneration simultaneously. `#[schemars(schema_with)]` overrides just
                this field's schema to `{"type": "array", "items": {}}`; `{}` is the equivalent "accepts
                anything" schema every generator DOES understand, and is what busbar-ui's own
                `openapi-prep.py` already rewrites `items: true` into client-side. This is the only
                `items: true` in the document; every other `additionalProperties: true` schemars emits
                elsewhere is a boolean in a position `kin-openapi` handles fine and is deliberately untouched.
            name (str):
            reported (HookReportedStatus | None):
            source (str): Always `"live"`. The response uses current core configuration and recorded metrics.
            note (None | str | Unset): A note explaining that native hooks do not echo running settings.
    """

    as_of: int

    desired: HookDesiredStatus

    drift: bool | None

    drift_keys: list[str]

    metrics: list[Any]

    name: str

    reported: HookReportedStatus | None

    source: str

    note: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")
        as_of = self.as_of

        desired = self.desired.to_dict()

        drift: bool | None
        drift = self.drift

        drift_keys = self.drift_keys

        metrics = self.metrics

        name = self.name

        reported: dict[str, Any] | None
        if isinstance(self.reported, HookReportedStatus):
            reported = self.reported.to_dict()
        else:
            reported = self.reported

        source = self.source

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["as_of"] = as_of
        field_dict["desired"] = desired
        field_dict["drift"] = drift
        field_dict["drift_keys"] = drift_keys
        field_dict["metrics"] = metrics
        field_dict["name"] = name
        field_dict["reported"] = reported
        field_dict["source"] = source
        if not isinstance(note, Unset):
            field_dict["note"] = note

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("HookStatusView.from_dict requires a mapping")
        d = dict(src_dict)
        as_of = d.pop("as_of")
        if not isinstance(as_of, int) or isinstance(as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if as_of < 0:
            raise ValueError("as_of must be >= 0")
        if as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

        desired = HookDesiredStatus.from_dict(d.pop("desired"))

        drift = _parse_drift(d.pop("drift"))

        _drift_keys = d.pop("drift_keys")
        if not isinstance(_drift_keys, list):
            raise TypeError("Expected a list for drift_keys")
        if not all(isinstance(item, str) for item in _drift_keys):
            raise TypeError("Invalid list element for drift_keys")
        drift_keys = cast("list[str]", _drift_keys)

        _metrics = d.pop("metrics")
        if not isinstance(_metrics, list):
            raise TypeError("Expected a list for metrics")
        metrics = cast("list[Any]", _metrics)

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        reported = _parse_reported(d.pop("reported"))

        source = d.pop("source")
        if not isinstance(source, str):
            raise TypeError("Expected a string for source")

        note = _parse_note(d.pop("note", UNSET))

        if cls is HookStatusView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            hook_status_view = cls(
                as_of,
                desired,
                drift,
                drift_keys,
                metrics,
                name,
                reported,
                source,
                note,
            )
        else:
            hook_status_view = cls(
                as_of=as_of,
                desired=desired,
                drift=drift,
                drift_keys=drift_keys,
                metrics=metrics,
                name=name,
                reported=reported,
                source=source,
                note=note,
            )

        if d or cls is not HookStatusView:
            hook_status_view.additional_properties = d
        return hook_status_view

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
from ..models.hook_desired_status import HookDesiredStatus
from ..models.hook_reported_status import HookReportedStatus
