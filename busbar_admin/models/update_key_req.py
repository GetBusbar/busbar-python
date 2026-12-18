from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.update_key_req_labels_type_0 import UpdateKeyReqLabelsType0


T = TypeVar("T", bound="UpdateKeyReq")

_GRANT_FIELD = re.compile(r"^allowed_[a-z][a-z0-9_]*$")


def _validate_grant(key: str, value: list[str] | None) -> None:
    if not isinstance(key, str) or _GRANT_FIELD.fullmatch(key) is None:
        raise ValueError("Unexpected fields for UpdateKeyReq")
    if value is not None and (not isinstance(value, list) or not all(isinstance(item, str) for item in value)):
        raise TypeError("Key grants must be lists of strings or None")


def _parse_allow_caller_credential(data: object) -> list[str] | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    if isinstance(data, list):
        _allow_caller_credential_type_0 = data
        if not isinstance(_allow_caller_credential_type_0, list):
            raise TypeError("Expected a list for allow_caller_credential_type_0")
        if not all(isinstance(item, str) for item in _allow_caller_credential_type_0):
            raise TypeError("Invalid list element for allow_caller_credential_type_0")
        allow_caller_credential_type_0 = cast("list[str]", _allow_caller_credential_type_0)

        return allow_caller_credential_type_0
    if _last_err is not None:
        raise ValueError("Invalid value for allow_caller_credential") from _last_err
    raise ValueError("Invalid value for allow_caller_credential")


def _parse_enabled(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for enabled")
    return cast("bool | None | Unset", data)


def _parse_expires_at(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for expires_at")
    return cast("int | None | Unset", data)


def _parse_group(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for group")
    return cast("None | str | Unset", data)


def _parse_labels(data: object) -> None | Unset | UpdateKeyReqLabelsType0:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            labels_type_0 = UpdateKeyReqLabelsType0.from_dict(data)

            return labels_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for labels") from _last_err
    raise ValueError("Invalid value for labels")


@_attrs_define(repr=False)
class UpdateKeyReq:
    """Partial update to an existing key. Keys are PURE AUTH (1.5.0), so the mutable surface is
    auth-shaped only. Every field is optional; only the present ones change. The credential and name are
    immutable here (rotate/recreate for those); grants, labels and expiry are replaced in place.

    `group` is THREE-STATE via serde double-option (`Option<Option<String>>`):
    - absent (`#[serde(default)]` -> outer `None`): leave the binding unchanged.
    - JSON `null` (`Some(None)`): UNBIND to no group (authed + unlimited).
    - a value (`Some(Some(name))`): REBIND to that group (must exist; mint-parity check).

    A single `Option<T>` could not tell absent from present-null, so a binding could never be
    cleared once set. `enabled` is a plain `Option<bool>` (a bool has no clear state). The 1.4.x
    per-key budget and rate cap fields are GONE: limits live on the group.

    Grants are each loaded plane's `allowed_<root term>` (a plane's member sets among the kinds it
    grants), lifted from the body before it is read here: each stated field replaces the key's grant
    of every kind its plane declares, by the mint's rules (a list = those items, `["*"]` alone = every
    item, `[]` = none); a kind not stated keeps its grant, except on a key minted with no grant at
    all, which is then held deny-by-default like a mint stating only these kinds. A field naming no
    loaded plane's grant is an unknown member and refuses the body.

        Attributes:
            allow_caller_credential (list[str] | None | Unset): The passthrough member sets (`upstream_credentials:
                passthrough`) this key may use bringing its own upstream key on the carrier those members read: the role
                binding's own `allow_caller_credential`. A list = those sets, `["*"]` = every such set, `[]` or absent none; no
                `allowed_<root term>` grant reaches such a set. Each name is a passthrough member set of the running
                configuration or `*`, else the mint or PATCH is refused 400 (BUSBAR-3188); a minter holding a mint ceiling may
                mint only what the ceiling's `allow_caller_credential` states. A view states `[]` on a key that holds none and
                `null` on a key that states no grant list.
            enabled (bool | None | Unset): Omitted or null preserves enabled; a boolean sets it.
            expires_at (int | None | Unset): The key's hard expiry, Unix seconds, in the future; `null` clears it; absent =
                unchanged.
                A token never outlives its own signed `exp`.
            group (None | str | Unset): Omitted preserves binding; null explicitly unbinds; a string rebinds to an existing
                group.
            labels (None | Unset | UpdateKeyReqLabelsType0): Replace the key's labels (the whole map), by the mint's label
                rules.
    """

    allow_caller_credential: list[str] | None | Unset = UNSET

    enabled: bool | None | Unset = UNSET

    expires_at: int | None | Unset = UNSET

    group: None | str | Unset = UNSET

    labels: None | Unset | UpdateKeyReqLabelsType0 = UNSET

    additional_properties: dict[str, list[str] | None] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.expires_at, Unset) and self.expires_at is not None:
            if not isinstance(self.expires_at, int) or isinstance(self.expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if self.expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if self.expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        allow_caller_credential: list[str] | None | Unset
        if isinstance(self.allow_caller_credential, Unset):
            allow_caller_credential = UNSET
        else:
            allow_caller_credential = self.allow_caller_credential

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        if not isinstance(self.expires_at, Unset) and self.expires_at is not None:
            if not isinstance(self.expires_at, int) or isinstance(self.expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if self.expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if self.expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")
        expires_at: int | None | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        labels: dict[str, Any] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, UpdateKeyReqLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            _validate_grant(prop_name, prop)
            field_dict[prop_name] = prop
        if not isinstance(allow_caller_credential, Unset):
            field_dict["allow_caller_credential"] = allow_caller_credential
        if not isinstance(enabled, Unset):
            field_dict["enabled"] = enabled
        if not isinstance(expires_at, Unset):
            field_dict["expires_at"] = expires_at
        if not isinstance(group, Unset):
            field_dict["group"] = group
        if not isinstance(labels, Unset):
            field_dict["labels"] = labels

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UpdateKeyReq.from_dict requires a mapping")
        d = dict(src_dict)

        allow_caller_credential = _parse_allow_caller_credential(d.pop("allow_caller_credential", UNSET))

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        if not isinstance(expires_at, Unset) and expires_at is not None:
            if not isinstance(expires_at, int) or isinstance(expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

        group = _parse_group(d.pop("group", UNSET))

        labels = _parse_labels(d.pop("labels", UNSET))

        if cls is UpdateKeyReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            update_key_req = cls(
                allow_caller_credential,
                enabled,
                expires_at,
                group,
                labels,
            )
        else:
            update_key_req = cls(
                allow_caller_credential=allow_caller_credential,
                enabled=enabled,
                expires_at=expires_at,
                group=group,
                labels=labels,
            )

        for prop_name, prop in d.items():
            _validate_grant(prop_name, prop)
        update_key_req.additional_properties = d
        return update_key_req

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> list[str] | None:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: list[str] | None) -> None:
        _validate_grant(key, value)
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.update_key_req_labels_type_0 import UpdateKeyReqLabelsType0
