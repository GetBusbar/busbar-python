from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.group_bucket_usage_view import GroupBucketUsageView


T = TypeVar("T", bound="GroupUsageView")


@_attrs_define(repr=False)
class GroupUsageView:
    """`GET /groups/{name}/usage`: one group's DERIVED current-window usage, one row per
    enforcement bucket (each `(window, set?)` its limits materialise), against that bucket's
    caps. The dashboard read: spend/tokens/requests per tier vs the budgets, straight off the
    ledger x the CURRENT rate card (reprice-on-read, nothing stored). A self-service client
    consumes this per group (`user:<sub>` leaf = one person's view) and re-scopes it.

        Attributes:
            as_of (int): Epoch seconds the read was taken at (the windows below are current AS OF this instant).
            buckets (list[GroupBucketUsageView]): One row per enforcement bucket, in the group's resolved bucket order.
                Empty for a group
                with only a `concurrent` limit (or none); there is no windowed ledger to read.
            enabled (bool): `false` = the group is FROZEN (`enabled: false`): every request through it rejects.
            group (str): The group name (echoed from the path).
    """

    as_of: int

    buckets: list[GroupBucketUsageView]

    enabled: bool

    group: str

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

        buckets = [buckets_item_data.to_dict() for buckets_item_data in self.buckets]

        enabled = self.enabled

        group = self.group

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["as_of"] = as_of
        field_dict["buckets"] = buckets
        field_dict["enabled"] = enabled
        field_dict["group"] = group

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("GroupUsageView.from_dict requires a mapping")
        d = dict(src_dict)
        as_of = d.pop("as_of")
        if not isinstance(as_of, int) or isinstance(as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if as_of < 0:
            raise ValueError("as_of must be >= 0")
        if as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

        _buckets = d.pop("buckets")
        if not isinstance(_buckets, list):
            raise TypeError("Expected a list for buckets")
        buckets = [GroupBucketUsageView.from_dict(buckets_item_data) for buckets_item_data in _buckets]

        enabled = d.pop("enabled")
        if not isinstance(enabled, bool):
            raise TypeError("Expected a boolean for enabled")

        group = d.pop("group")
        if not isinstance(group, str):
            raise TypeError("Expected a string for group")

        if cls is GroupUsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            group_usage_view = cls(
                as_of,
                buckets,
                enabled,
                group,
            )
        else:
            group_usage_view = cls(
                as_of=as_of,
                buckets=buckets,
                enabled=enabled,
                group=group,
            )

        if d or cls is not GroupUsageView:
            group_usage_view.additional_properties = d
        return group_usage_view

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
from ..models.group_bucket_usage_view import GroupBucketUsageView
