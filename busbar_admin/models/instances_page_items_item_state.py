from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.instances_page_items_item_state_reason_type_0 import InstancesPageItemsItemStateReasonType0


T = TypeVar("T", bound="InstancesPageItemsItemState")


def _parse_reason(data: object) -> InstancesPageItemsItemStateReasonType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            reason_type_0 = InstancesPageItemsItemStateReasonType0.from_dict(data)

            return reason_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for reason") from _last_err
    raise ValueError("Invalid value for reason")


@_attrs_define(repr=False)
class InstancesPageItemsItemState:
    """
    Attributes:
        reason (InstancesPageItemsItemStateReasonType0 | None):
        since (int):
        status (str):
    """

    reason: InstancesPageItemsItemStateReasonType0 | None

    since: int

    status: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.since, int) or isinstance(self.since, bool):
            raise TypeError("Expected an integer for since")
        if self.since < 0:
            raise ValueError("since must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        reason: dict[str, Any] | None
        if isinstance(self.reason, InstancesPageItemsItemStateReasonType0):
            reason = self.reason.to_dict()
        else:
            reason = self.reason

        if not isinstance(self.since, int) or isinstance(self.since, bool):
            raise TypeError("Expected an integer for since")
        if self.since < 0:
            raise ValueError("since must be >= 0")
        since = self.since

        status = self.status

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["reason"] = reason
        field_dict["since"] = since
        field_dict["status"] = status

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InstancesPageItemsItemState.from_dict requires a mapping")
        d = dict(src_dict)

        reason = _parse_reason(d.pop("reason"))

        since = d.pop("since")
        if not isinstance(since, int) or isinstance(since, bool):
            raise TypeError("Expected an integer for since")
        if since < 0:
            raise ValueError("since must be >= 0")

        status = d.pop("status")
        if not isinstance(status, str):
            raise TypeError("Expected a string for status")

        if cls is InstancesPageItemsItemState:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            instances_page_items_item_state = cls(
                reason,
                since,
                status,
            )
        else:
            instances_page_items_item_state = cls(
                reason=reason,
                since=since,
                status=status,
            )

        if d or cls is not InstancesPageItemsItemState:
            instances_page_items_item_state.additional_properties = d
        return instances_page_items_item_state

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
from ..models.instances_page_items_item_state_reason_type_0 import InstancesPageItemsItemStateReasonType0
