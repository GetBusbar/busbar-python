from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="RestartReq")


@_attrs_define(repr=False)
class RestartReq:
    """The `POST /api/v1/admin/restart` body. Absent is the same as `{}`.

    Attributes:
        confirm (bool | Unset): Proceed even though no supervisor was detected. Exiting only restarts busbar if
            something
            restarts it; without this an undetected supervisor is refused rather than risking the
            gateway staying down. Default: False.
    """

    confirm: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        confirm = self.confirm

        field_dict: dict[str, Any] = {}
        if not isinstance(confirm, Unset):
            field_dict["confirm"] = confirm

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RestartReq.from_dict requires a mapping")
        d = dict(src_dict)
        confirm = d.pop("confirm", UNSET)
        if not isinstance(confirm, Unset) and (not isinstance(confirm, bool)):
            raise TypeError("Expected a boolean for confirm")

        if d:
            raise ValueError("Unexpected fields for RestartReq")
        restart_req = cls(
            confirm=confirm,
        )

        return restart_req
