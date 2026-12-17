from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.info_readiness_reason import InfoReadinessReason


T = TypeVar("T", bound="InfoReadiness")


@_attrs_define(repr=False)
class InfoReadiness:
    """`InfoView.readiness`: this process's admission readiness from the source `GET /readyz` judges.

    Attributes:
        ready (bool): True exactly when `reasons` is empty and `GET /readyz` answers 200.
        reasons (list[InfoReadinessReason]): Every reason this process is not ready, empty when it is.
    """

    ready: bool

    reasons: list[InfoReadinessReason]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ready = self.ready

        reasons = [reasons_item_data.to_dict() for reasons_item_data in self.reasons]

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["ready"] = ready
        field_dict["reasons"] = reasons

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InfoReadiness.from_dict requires a mapping")
        d = dict(src_dict)
        ready = d.pop("ready")
        if not isinstance(ready, bool):
            raise TypeError("Expected a boolean for ready")

        _reasons = d.pop("reasons")
        if not isinstance(_reasons, list):
            raise TypeError("Expected a list for reasons")
        reasons = [InfoReadinessReason.from_dict(reasons_item_data) for reasons_item_data in _reasons]

        if cls is InfoReadiness:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            info_readiness = cls(
                ready,
                reasons,
            )
        else:
            info_readiness = cls(
                ready=ready,
                reasons=reasons,
            )

        if d or cls is not InfoReadiness:
            info_readiness.additional_properties = d
        return info_readiness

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
from ..models.info_readiness_reason import InfoReadinessReason
