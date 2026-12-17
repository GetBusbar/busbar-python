from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.whoami_credential import WhoamiCredential
    from ..models.whoami_rates import WhoamiRates


T = TypeVar("T", bound="WhoamiView")


def _parse_scope(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for scope")
    return cast("None | str", data)


@_attrs_define(repr=False)
class WhoamiView:
    """`GET /whoami`.

    Attributes:
        credential (WhoamiCredential): The credential behind the caller.
        principal (str): The caller's principal id (`key:<id>` for a key).
        rate (WhoamiRates): The four budget classes, by name.
        require_if_match (bool): Whether mutations must carry `If-Match`.
        scope (None | str): `read-only` or `full`; `null` when the credential earns neither.
        verbs (list[str]): Every verb this caller may call, sorted.
        verbs_all (bool): Whether the caller holds every verb within its scope.
    """

    credential: WhoamiCredential

    principal: str

    rate: WhoamiRates

    require_if_match: bool

    scope: None | str

    verbs: list[str]

    verbs_all: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential.to_dict()

        principal = self.principal

        rate = self.rate.to_dict()

        require_if_match = self.require_if_match

        scope: None | str
        scope = self.scope

        verbs = self.verbs

        verbs_all = self.verbs_all

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["credential"] = credential
        field_dict["principal"] = principal
        field_dict["rate"] = rate
        field_dict["require_if_match"] = require_if_match
        field_dict["scope"] = scope
        field_dict["verbs"] = verbs
        field_dict["verbs_all"] = verbs_all

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("WhoamiView.from_dict requires a mapping")
        d = dict(src_dict)
        credential = WhoamiCredential.from_dict(d.pop("credential"))

        principal = d.pop("principal")
        if not isinstance(principal, str):
            raise TypeError("Expected a string for principal")

        rate = WhoamiRates.from_dict(d.pop("rate"))

        require_if_match = d.pop("require_if_match")
        if not isinstance(require_if_match, bool):
            raise TypeError("Expected a boolean for require_if_match")

        scope = _parse_scope(d.pop("scope"))

        _verbs = d.pop("verbs")
        if not isinstance(_verbs, list):
            raise TypeError("Expected a list for verbs")
        if not all(isinstance(item, str) for item in _verbs):
            raise TypeError("Invalid list element for verbs")
        verbs = cast("list[str]", _verbs)

        verbs_all = d.pop("verbs_all")
        if not isinstance(verbs_all, bool):
            raise TypeError("Expected a boolean for verbs_all")

        if cls is WhoamiView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            whoami_view = cls(
                credential,
                principal,
                rate,
                require_if_match,
                scope,
                verbs,
                verbs_all,
            )
        else:
            whoami_view = cls(
                credential=credential,
                principal=principal,
                rate=rate,
                require_if_match=require_if_match,
                scope=scope,
                verbs=verbs,
                verbs_all=verbs_all,
            )

        if d or cls is not WhoamiView:
            whoami_view.additional_properties = d
        return whoami_view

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
from ..models.whoami_credential import WhoamiCredential
from ..models.whoami_rates import WhoamiRates
