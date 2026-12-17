from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.group_usage_view import GroupUsageView
    from ..models.limit_view import LimitView


T = TypeVar("T", bound="GroupView")


def _parse_child_default(data: object) -> list[LimitView] | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, list):
            _child_default_type_0 = data
            if not isinstance(_child_default_type_0, list):
                raise TypeError("Expected a list for child_default_type_0")
            child_default_type_0 = [
                LimitView.from_dict(child_default_type_0_item_data)
                for child_default_type_0_item_data in _child_default_type_0
            ]

            return child_default_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for child_default") from _last_err
    raise ValueError("Invalid value for child_default")


def _parse_parent(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for parent")
    return cast("None | str | Unset", data)


def _parse_usage(data: object) -> GroupUsageView | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "group" in data and "enabled" in data and "buckets" in data and "as_of" in data:
            usage_type_0 = GroupUsageView.from_dict(data)

            return usage_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for usage") from _last_err
    raise ValueError("Invalid value for usage")


@_attrs_define(repr=False)
class GroupView:
    """A group definition in the registry read (`GET /api/v1/admin/groups`,
    `GET /api/v1/admin/groups/{name}`): the limit-tree read surface. Projects the `groups:` config
    entry faithfully (parent chain, enabled freeze flag, the ordered limits, the `child_default`
    budget template for auto-provisioned children), never a secret. This is the READ shape; the
    WRITE verbs accept a `GroupCfg` verbatim (paste a config.yaml group block). Additive-only.

        Attributes:
            enabled (bool): `false` FREEZES the group (every request charging through it is rejected; history kept).
            limits (list[LimitView]): The group's own limits, enforced together (AND). Order preserved from config.
            name (str):
            child_default (list[LimitView] | None | Unset): The limit template stamped onto children auto-provisioned under
                this group (e.g. a
                `user:<sub>` leaf on first self-mint). Skipped from the body when the group sets none.
            parent (None | str | Unset): The parent group whose limits this one is ANDed under (the enforcement chain).
                `None` = a
                root group. Skipped from the body when absent.
            usage (GroupUsageView | None | Unset): `GET /groups?include=usage`: this group's `GET /groups/{name}/usage`
                body. Absent unless asked.
    """

    enabled: bool

    limits: list[LimitView]

    name: str

    child_default: list[LimitView] | None | Unset = UNSET

    parent: None | str | Unset = UNSET

    usage: GroupUsageView | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        limits = [limits_item_data.to_dict() for limits_item_data in self.limits]

        name = self.name

        child_default: list[dict[str, Any]] | None | Unset
        if isinstance(self.child_default, Unset):
            child_default = UNSET
        elif isinstance(self.child_default, list):
            child_default = [
                child_default_type_0_item_data.to_dict() for child_default_type_0_item_data in self.child_default
            ]

        else:
            child_default = self.child_default

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        usage: dict[str, Any] | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        elif isinstance(self.usage, GroupUsageView):
            usage = self.usage.to_dict()
        else:
            usage = self.usage

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["enabled"] = enabled
        field_dict["limits"] = limits
        field_dict["name"] = name
        if not isinstance(child_default, Unset):
            field_dict["child_default"] = child_default
        if not isinstance(parent, Unset):
            field_dict["parent"] = parent
        if not isinstance(usage, Unset):
            field_dict["usage"] = usage

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("GroupView.from_dict requires a mapping")
        d = dict(src_dict)
        enabled = d.pop("enabled")
        if not isinstance(enabled, bool):
            raise TypeError("Expected a boolean for enabled")

        _limits = d.pop("limits")
        if not isinstance(_limits, list):
            raise TypeError("Expected a list for limits")
        limits = [LimitView.from_dict(limits_item_data) for limits_item_data in _limits]

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        child_default = _parse_child_default(d.pop("child_default", UNSET))

        parent = _parse_parent(d.pop("parent", UNSET))

        usage = _parse_usage(d.pop("usage", UNSET))

        if cls is GroupView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            group_view = cls(
                enabled,
                limits,
                name,
                child_default,
                parent,
                usage,
            )
        else:
            group_view = cls(
                enabled=enabled,
                limits=limits,
                name=name,
                child_default=child_default,
                parent=parent,
                usage=usage,
            )

        if d or cls is not GroupView:
            group_view.additional_properties = d
        return group_view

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
from ..models.group_usage_view import GroupUsageView
from ..models.limit_view import LimitView
