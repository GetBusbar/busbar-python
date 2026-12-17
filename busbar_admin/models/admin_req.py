from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset, to_standard_json

T = TypeVar("T", bound="AdminReq")


def _parse_verbs(data: object) -> list[str] | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    if isinstance(data, list):
        _verbs_type_0 = data
        if not isinstance(_verbs_type_0, list):
            raise TypeError("Expected a list for verbs_type_0")
        if not all(isinstance(item, str) for item in _verbs_type_0):
            raise TypeError("Invalid list element for verbs_type_0")
        verbs_type_0 = cast("list[str]", _verbs_type_0)

        return verbs_type_0
    if _last_err is not None:
        raise ValueError("Invalid value for verbs") from _last_err
    raise ValueError("Invalid value for verbs")


@_attrs_define(repr=False)
class AdminReq:
    """`POST /keys` `admin`: the grant that makes the key an admin credential.

    Attributes:
        scope (str): `read-only` or `full`: the ceiling of every verb the key holds.
        verbs (list[str] | None | Unset): The verbs held, each from the closed verb table. Absent or empty = every verb
            within `scope`.
    """

    scope: str

    verbs: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        verbs: list[str] | None | Unset
        if isinstance(self.verbs, Unset):
            verbs = UNSET
        else:
            verbs = self.verbs

        field_dict: dict[str, Any] = {
            "scope": scope,
        }
        if not isinstance(verbs, Unset):
            field_dict["verbs"] = verbs

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AdminReq.from_dict requires a mapping")
        d = dict(src_dict)
        scope = d.pop("scope")
        if not isinstance(scope, str):
            raise TypeError("Expected a string for scope")

        verbs = _parse_verbs(d.pop("verbs", UNSET))

        if d:
            raise ValueError("Unexpected fields for AdminReq")
        if cls is AdminReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            admin_req = cls(
                scope,
                verbs,
            )
        else:
            admin_req = cls(
                scope=scope,
                verbs=verbs,
            )

        return admin_req
