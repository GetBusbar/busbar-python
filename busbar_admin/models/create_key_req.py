from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.admin_req import AdminReq
    from ..models.create_key_req_labels import CreateKeyReqLabels


T = TypeVar("T", bound="CreateKeyReq")

_GRANT_FIELD = re.compile(r"^allowed_[a-z][a-z0-9_]*$")


def _validate_grant(key: str, value: list[str] | None) -> None:
    if not isinstance(key, str) or _GRANT_FIELD.fullmatch(key) is None:
        raise ValueError("Unexpected fields for CreateKeyReq")
    if value is not None and (not isinstance(value, list) or not all(isinstance(item, str) for item in value)):
        raise TypeError("Key grants must be lists of strings or None")


def _parse_admin(data: object) -> AdminReq | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "scope" in data:
            admin_type_0 = AdminReq.from_dict(data)

            return admin_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for admin") from _last_err
    raise ValueError("Invalid value for admin")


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


def _parse_audience(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for audience")
    return cast("None | str | Unset", data)


def _parse_expires_at(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for expires_at")
    return cast("int | None | Unset", data)


def _parse_expires_in(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for expires_in")
    return cast("None | str | Unset", data)


def _parse_group(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for group")
    return cast("None | str | Unset", data)


def _parse_parent(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for parent")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class CreateKeyReq:
    """`POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed expiring token. A minted
    key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rate/budget cap on a key: all
    enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the removed
    1.4.x fields (per-key budget, rate caps, budget_period) fail loudly.

        Attributes:
            name (str):
            admin (AdminReq | None | Unset): Make this key an ADMIN credential (ADMIN-API r5 section 2.1): a scope ceiling
                and the verbs
                held. Only a `full` principal may mint one, and an admin key carries no other grant.
            allow_caller_credential (list[str] | None | Unset): The passthrough member sets (`upstream_credentials:
                passthrough`) this key may use bringing its own upstream key on the carrier those members read: the role
                binding's own `allow_caller_credential`. A list = those sets, `["*"]` = every such set, `[]` or absent none; no
                `allowed_<root term>` grant reaches such a set. Each name is a passthrough member set of the running
                configuration or `*`, else the mint or PATCH is refused 400 (BUSBAR-3188); a minter holding a mint ceiling may
                mint only what the ceiling's `allow_caller_credential` states. A view states `[]` on a key that holds none and
                `null` on a key that states no grant list.
            audience (None | str | Unset): Optional exact resource audience for this bearer; omitted preserves ordinary key
                tokens.
            expires_at (int | None | Unset): Token expiry as an absolute Unix-seconds timestamp. Mutually exclusive with
                `expires_in`.
            expires_in (None | str | Unset): Token lifetime as a duration string (`7d`, `24h`, `30m`, `3600s`) - the token's
                `exp` is
                `now + expires_in`. Mutually exclusive with `expires_at`. Absent (and no `expires_at`) => a
                sane long default (see `DEFAULT_KEY_TTL_SECS`).
            group (None | str | Unset): The `groups:` bucket this key binds to (at most one). A key with NO group is authed
                +
                unlimited (access only). If the named group EXISTS, the key binds to it. If it does NOT
                exist, the mint 400s UNLESS `parent` is given, in which case it is AUTO-PROVISIONED as a leaf under
                `parent` (self-service; see `parent`).
            issue (list[str] | Unset): Issued credential kinds to ALSO mint beside the token: each entry names the issued
                kind an
                admitted auth plugin declares (its `D_ISSUED_KIND`), minted to that plugin's declared shape.
                A mint issues at most one. Each issued credential is returned ONCE in the answer's `issued`.
            labels (CreateKeyReqLabels | Unset): Optional mint-time labels echoed onto this key's metric series; never
                interpreted by
                enforcement.
            parent (None | str | Unset): AUTO-PROVISION target: the EXISTING parent group under which to create
                `group` as a leaf when `group` does not yet exist: the first-self-mint materialization of a
                `user:<sub>` personal budget bucket. The new leaf's limits come from the nearest-ancestor
                `child_default` template (inherit-only when none up the chain), created through the same
                validate-at-the-door path as `POST /groups`. If `group` ALREADY exists, `parent` must equal
                its actual parent (else 409); a mint never re-homes an existing group. Ignored when `group`
                is absent (a key with no group has nothing to provision).
    """

    name: str

    admin: AdminReq | None | Unset = UNSET

    allow_caller_credential: list[str] | None | Unset = UNSET

    audience: None | str | Unset = UNSET

    expires_at: int | None | Unset = UNSET

    expires_in: None | str | Unset = UNSET

    group: None | str | Unset = UNSET

    issue: list[str] | Unset = UNSET

    labels: CreateKeyReqLabels | Unset = UNSET

    parent: None | str | Unset = UNSET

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
        name = self.name

        admin: dict[str, Any] | None | Unset
        if isinstance(self.admin, Unset):
            admin = UNSET
        elif isinstance(self.admin, AdminReq):
            admin = self.admin.to_dict()
        else:
            admin = self.admin

        allow_caller_credential: list[str] | None | Unset
        if isinstance(self.allow_caller_credential, Unset):
            allow_caller_credential = UNSET
        else:
            allow_caller_credential = self.allow_caller_credential

        audience: None | str | Unset
        if isinstance(self.audience, Unset):
            audience = UNSET
        else:
            audience = self.audience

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

        expires_in: None | str | Unset
        if isinstance(self.expires_in, Unset):
            expires_in = UNSET
        else:
            expires_in = self.expires_in

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        issue: list[str] | Unset = UNSET
        if not isinstance(self.issue, Unset):
            issue = self.issue

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            _validate_grant(prop_name, prop)
            field_dict[prop_name] = prop
        field_dict["name"] = name
        if not isinstance(admin, Unset):
            field_dict["admin"] = admin
        if not isinstance(allow_caller_credential, Unset):
            field_dict["allow_caller_credential"] = allow_caller_credential
        if not isinstance(audience, Unset):
            field_dict["audience"] = audience
        if not isinstance(expires_at, Unset):
            field_dict["expires_at"] = expires_at
        if not isinstance(expires_in, Unset):
            field_dict["expires_in"] = expires_in
        if not isinstance(group, Unset):
            field_dict["group"] = group
        if not isinstance(issue, Unset):
            field_dict["issue"] = issue
        if not isinstance(labels, Unset):
            field_dict["labels"] = labels
        if not isinstance(parent, Unset):
            field_dict["parent"] = parent

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CreateKeyReq.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        admin = _parse_admin(d.pop("admin", UNSET))

        allow_caller_credential = _parse_allow_caller_credential(d.pop("allow_caller_credential", UNSET))

        audience = _parse_audience(d.pop("audience", UNSET))

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        if not isinstance(expires_at, Unset) and expires_at is not None:
            if not isinstance(expires_at, int) or isinstance(expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

        expires_in = _parse_expires_in(d.pop("expires_in", UNSET))

        group = _parse_group(d.pop("group", UNSET))

        _issue = d.pop("issue", UNSET)
        issue: list[str] | Unset = UNSET
        if _issue is not UNSET:
            if not isinstance(_issue, list):
                raise TypeError("Expected a list for issue")
            if not all(isinstance(item, str) for item in _issue):
                raise TypeError("Invalid list element for issue")
            issue = cast("list[str]", _issue)

        _labels = d.pop("labels", UNSET)
        labels: CreateKeyReqLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = CreateKeyReqLabels.from_dict(_labels)

        parent = _parse_parent(d.pop("parent", UNSET))

        if cls is CreateKeyReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            create_key_req = cls(
                name,
                admin,
                allow_caller_credential,
                audience,
                expires_at,
                expires_in,
                group,
                issue,
                labels,
                parent,
            )
        else:
            create_key_req = cls(
                name=name,
                admin=admin,
                allow_caller_credential=allow_caller_credential,
                audience=audience,
                expires_at=expires_at,
                expires_in=expires_in,
                group=group,
                issue=issue,
                labels=labels,
                parent=parent,
            )

        for prop_name, prop in d.items():
            _validate_grant(prop_name, prop)
        create_key_req.additional_properties = d
        return create_key_req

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
from ..models.admin_req import AdminReq
from ..models.create_key_req_labels import CreateKeyReqLabels
