from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_diff_global_hooks import ConfigDiffGlobalHooks
    from ..models.config_diff_hooks import ConfigDiffHooks


T = TypeVar("T", bound="ConfigDiffView")


def _parse_global_hooks(data: object) -> ConfigDiffGlobalHooks | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "from" in data and "to" in data:
            global_hooks_type_0 = ConfigDiffGlobalHooks.from_dict(data)

            return global_hooks_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for global_hooks") from _last_err
    raise ValueError("Invalid value for global_hooks")


@_attrs_define(repr=False)
class ConfigDiffView:
    """`GET /config/diff`: structured hook-surface diff between two retained versions. `global_hooks` is
    present only when the global wiring differed between the two sides.

        Attributes:
            from_ (int):
            hooks (ConfigDiffHooks): The `hooks` object of a `GET /config/diff`: hook names added / removed / changed
                between the two
                versions.
            to (int):
            global_hooks (ConfigDiffGlobalHooks | None | Unset):
    """

    from_: int

    hooks: ConfigDiffHooks

    to: int

    global_hooks: ConfigDiffGlobalHooks | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.from_, int) or isinstance(self.from_, bool):
            raise TypeError("Expected an integer for from")
        if self.from_ < 0:
            raise ValueError("from must be >= 0")
        if self.from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")
        from_ = self.from_

        hooks = self.hooks.to_dict()

        if not isinstance(self.to, int) or isinstance(self.to, bool):
            raise TypeError("Expected an integer for to")
        if self.to < 0:
            raise ValueError("to must be >= 0")
        if self.to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")
        to = self.to

        global_hooks: dict[str, Any] | None | Unset
        if isinstance(self.global_hooks, Unset):
            global_hooks = UNSET
        elif isinstance(self.global_hooks, ConfigDiffGlobalHooks):
            global_hooks = self.global_hooks.to_dict()
        else:
            global_hooks = self.global_hooks

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["from"] = from_
        field_dict["hooks"] = hooks
        field_dict["to"] = to
        if not isinstance(global_hooks, Unset):
            field_dict["global_hooks"] = global_hooks

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigDiffView.from_dict requires a mapping")
        d = dict(src_dict)
        from_ = d.pop("from")
        if not isinstance(from_, int) or isinstance(from_, bool):
            raise TypeError("Expected an integer for from")
        if from_ < 0:
            raise ValueError("from must be >= 0")
        if from_ > 18446744073709551615:
            raise ValueError("from must be <= 18446744073709551615")

        hooks = ConfigDiffHooks.from_dict(d.pop("hooks"))

        to = d.pop("to")
        if not isinstance(to, int) or isinstance(to, bool):
            raise TypeError("Expected an integer for to")
        if to < 0:
            raise ValueError("to must be >= 0")
        if to > 18446744073709551615:
            raise ValueError("to must be <= 18446744073709551615")

        global_hooks = _parse_global_hooks(d.pop("global_hooks", UNSET))

        if cls is ConfigDiffView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_diff_view = cls(
                from_,
                hooks,
                to,
                global_hooks,
            )
        else:
            config_diff_view = cls(
                from_=from_,
                hooks=hooks,
                to=to,
                global_hooks=global_hooks,
            )

        if d or cls is not ConfigDiffView:
            config_diff_view.additional_properties = d
        return config_diff_view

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
from ..models.config_diff_global_hooks import ConfigDiffGlobalHooks
from ..models.config_diff_hooks import ConfigDiffHooks
