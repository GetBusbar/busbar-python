from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.key_admin_view import KeyAdminView
    from ..models.key_credential_view import KeyCredentialView
    from ..models.key_revocation_view import KeyRevocationView
    from ..models.key_rotation_view import KeyRotationView
    from ..models.rotated_key_view_labels import RotatedKeyViewLabels


T = TypeVar("T", bound="RotatedKeyView")


def _parse_admin(data: object) -> KeyAdminView | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "scope" in data and "verbs" in data and "verbs_all" in data:
            admin_type_0 = KeyAdminView.from_dict(data)

            return admin_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for admin") from _last_err
    raise ValueError("Invalid value for admin")


def _parse_binding_mode(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for binding_mode")
    return cast("None | str", data)


def _parse_deleted_at(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for deleted_at")
    return cast("int | None", data)


def _parse_group(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for group")
    return cast("None | str", data)


def _parse_idp_subject(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for idp_subject")
    return cast("None | str", data)


def _parse_minted_by(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for minted_by")
    return cast("None | str", data)


def _parse_minted_via(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for minted_via")
    return cast("None | str", data)


def _parse_revocation(data: object) -> KeyRevocationView | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "reason" in data and "at" in data:
            revocation_type_0 = KeyRevocationView.from_dict(data)

            return revocation_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for revocation") from _last_err
    raise ValueError("Invalid value for revocation")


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


def _parse_aud(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for aud")
    return cast("None | str | Unset", data)


def _parse_expires_at(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for expires_at")
    return cast("int | None | Unset", data)


def _parse_secret(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for secret")
    return cast("None | str | Unset", data)


def _parse_token(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for token")
    return cast("None | str | Unset", data)


def _parse_additional_property(data: object) -> list[str] | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    if isinstance(data, list):
        _additional_property_type_0 = data
        if not isinstance(_additional_property_type_0, list):
            raise TypeError("Expected a list for AdditionalProperty_type_0")
        if not all(isinstance(item, str) for item in _additional_property_type_0):
            raise TypeError("Invalid list element for AdditionalProperty_type_0")
        additional_property_type_0 = cast("list[str]", _additional_property_type_0)

        return additional_property_type_0
    if _last_err is not None:
        raise ValueError("Invalid value for additional_property") from _last_err
    raise ValueError("Invalid value for additional_property")


@_attrs_define(repr=False)
class RotatedKeyView:
    """`POST /keys/{id}/rotate`: the key metadata plus the ONCE-shown fresh CREDENTIAL. Exactly one of
    `token`+`expires_at` (a 1.5.0 signed-token key: a new token at a new binding generation, every
    prior token now rejected) or `secret` (a legacy hashed-secret key) is present.

        Attributes:
            admin (KeyAdminView | None): The admin grant (ADMIN-API r5 section 2.1): `{scope, verbs, verbs_all}`; `null` on
                a data-plane key.
            binding_mode (None | str):
            created_at (int):
            credentials (list[KeyCredentialView]): The request-signing credential index: public ids only, never a secret.
            deleted_at (int | None):
            enabled (bool):
            etag (str): The key's ETag over its stored row (`If-Match` takes it). It never moves for a last-used
                flush or a denylist sync; a rename, a rotation or any other edit of the row moves it.
            group (None | str):
            id (str):
            idp_subject (None | str):
            labels (RotatedKeyViewLabels):
            minted_by (None | str): The principal that minted the key (an app-admin's id); `null` for a self-minted key.
            minted_via (None | str): The identity-provider instance that minted a self-serve key.
            name (str):
            origin (Any): `"created"`, or `{"migrated_from": "1.5.5"}` for a key the migration carried over.
            revocation (KeyRevocationView | None): Why and when the key was revoked; `null` unless `state` is `revoked`.
            rotation (KeyRotationView): `KeyView.rotation`: `generation` and `count` are decimal strings.
            state (str): Same field as `KeyView.state`; rotate does not change `enabled`/revoked/tombstoned
                status, so this reflects whatever the key's disposition already was (rotating a `disabled` or
                `revoked` key is legal and leaves it exactly that; only a `tombstoned` key refuses to rotate,
                which surfaces as 404 instead of this response).
            allow_caller_credential (list[str] | None | Unset): The passthrough member sets (`upstream_credentials:
                passthrough`) this key may use bringing its own upstream key on the carrier those members read: the role
                binding's own `allow_caller_credential`. A list = those sets, `["*"]` = every such set, `[]` or absent none; no
                `allowed_<root term>` grant reaches such a set. Each name is a passthrough member set of the running
                configuration or `*`, else the mint or PATCH is refused 400 (BUSBAR-3188); a minter holding a mint ceiling may
                mint only what the ceiling's `allow_caller_credential` states. A view states `[]` on a key that holds none and
                `null` on a key that states no grant list.
            aud (None | str | Unset): The audience (one protected resource) every token of this key is bound to; omitted on
                a key minted without one. Set at mint, never changed by `PATCH`.
            expires_at (int | None | Unset): Unix-seconds expiry of the re-minted signed token (present with `token`).
            secret (None | str | Unset): The fresh bearer secret, shown EXACTLY once (legacy hashed-secret keys only).
            token (None | str | Unset): The fresh busbar-SIGNED token, shown EXACTLY once (signed-token keys).
    """

    admin: KeyAdminView | None

    binding_mode: None | str

    created_at: int

    credentials: list[KeyCredentialView]

    deleted_at: int | None

    enabled: bool

    etag: str

    group: None | str

    id: str

    idp_subject: None | str

    labels: RotatedKeyViewLabels

    minted_by: None | str

    minted_via: None | str

    name: str

    origin: Any

    revocation: KeyRevocationView | None

    rotation: KeyRotationView

    state: str

    allow_caller_credential: list[str] | None | Unset = UNSET

    aud: None | str | Unset = UNSET

    expires_at: int | None | Unset = UNSET

    secret: None | str | Unset = UNSET

    token: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.created_at, int) or isinstance(self.created_at, bool):
            raise TypeError("Expected an integer for created_at")
        if self.created_at < 0:
            raise ValueError("created_at must be >= 0")
        if self.created_at > 18446744073709551615:
            raise ValueError("created_at must be <= 18446744073709551615")
        if self.deleted_at is not None:
            if not isinstance(self.deleted_at, int) or isinstance(self.deleted_at, bool):
                raise TypeError("Expected an integer for deleted_at")
            if self.deleted_at < 0:
                raise ValueError("deleted_at must be >= 0")
            if self.deleted_at > 18446744073709551615:
                raise ValueError("deleted_at must be <= 18446744073709551615")
        if not isinstance(self.expires_at, Unset) and self.expires_at is not None:
            if not isinstance(self.expires_at, int) or isinstance(self.expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if self.expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if self.expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        admin: dict[str, Any] | None
        if isinstance(self.admin, KeyAdminView):
            admin = self.admin.to_dict()
        else:
            admin = self.admin

        binding_mode: None | str
        binding_mode = self.binding_mode

        if not isinstance(self.created_at, int) or isinstance(self.created_at, bool):
            raise TypeError("Expected an integer for created_at")
        if self.created_at < 0:
            raise ValueError("created_at must be >= 0")
        if self.created_at > 18446744073709551615:
            raise ValueError("created_at must be <= 18446744073709551615")
        created_at = self.created_at

        credentials = [credentials_item_data.to_dict() for credentials_item_data in self.credentials]

        if self.deleted_at is not None:
            if not isinstance(self.deleted_at, int) or isinstance(self.deleted_at, bool):
                raise TypeError("Expected an integer for deleted_at")
            if self.deleted_at < 0:
                raise ValueError("deleted_at must be >= 0")
            if self.deleted_at > 18446744073709551615:
                raise ValueError("deleted_at must be <= 18446744073709551615")
        deleted_at: int | None
        deleted_at = self.deleted_at

        enabled = self.enabled

        etag = self.etag

        group: None | str
        group = self.group

        id = self.id

        idp_subject: None | str
        idp_subject = self.idp_subject

        labels = self.labels.to_dict()

        minted_by: None | str
        minted_by = self.minted_by

        minted_via: None | str
        minted_via = self.minted_via

        name = self.name

        origin = self.origin

        revocation: dict[str, Any] | None
        if isinstance(self.revocation, KeyRevocationView):
            revocation = self.revocation.to_dict()
        else:
            revocation = self.revocation

        rotation = self.rotation.to_dict()

        state = self.state

        allow_caller_credential: list[str] | None | Unset
        if isinstance(self.allow_caller_credential, Unset):
            allow_caller_credential = UNSET
        else:
            allow_caller_credential = self.allow_caller_credential

        aud: None | str | Unset
        if isinstance(self.aud, Unset):
            aud = UNSET
        else:
            aud = self.aud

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

        secret: None | str | Unset
        if isinstance(self.secret, Unset):
            secret = UNSET
        else:
            secret = self.secret

        token: None | str | Unset
        if isinstance(self.token, Unset):
            token = UNSET
        else:
            token = self.token

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop
        field_dict["admin"] = admin
        field_dict["binding_mode"] = binding_mode
        field_dict["created_at"] = created_at
        field_dict["credentials"] = credentials
        field_dict["deleted_at"] = deleted_at
        field_dict["enabled"] = enabled
        field_dict["etag"] = etag
        field_dict["group"] = group
        field_dict["id"] = id
        field_dict["idp_subject"] = idp_subject
        field_dict["labels"] = labels
        field_dict["minted_by"] = minted_by
        field_dict["minted_via"] = minted_via
        field_dict["name"] = name
        field_dict["origin"] = origin
        field_dict["revocation"] = revocation
        field_dict["rotation"] = rotation
        field_dict["state"] = state
        if not isinstance(allow_caller_credential, Unset):
            field_dict["allow_caller_credential"] = allow_caller_credential
        if not isinstance(aud, Unset):
            field_dict["aud"] = aud
        if not isinstance(expires_at, Unset):
            field_dict["expires_at"] = expires_at
        if not isinstance(secret, Unset):
            field_dict["secret"] = secret
        if not isinstance(token, Unset):
            field_dict["token"] = token

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("RotatedKeyView.from_dict requires a mapping")
        d = dict(src_dict)

        admin = _parse_admin(d.pop("admin"))

        binding_mode = _parse_binding_mode(d.pop("binding_mode"))

        created_at = d.pop("created_at")
        if not isinstance(created_at, int) or isinstance(created_at, bool):
            raise TypeError("Expected an integer for created_at")
        if created_at < 0:
            raise ValueError("created_at must be >= 0")
        if created_at > 18446744073709551615:
            raise ValueError("created_at must be <= 18446744073709551615")

        _credentials = d.pop("credentials")
        if not isinstance(_credentials, list):
            raise TypeError("Expected a list for credentials")
        credentials = [KeyCredentialView.from_dict(credentials_item_data) for credentials_item_data in _credentials]

        deleted_at = _parse_deleted_at(d.pop("deleted_at"))

        if deleted_at is not None:
            if not isinstance(deleted_at, int) or isinstance(deleted_at, bool):
                raise TypeError("Expected an integer for deleted_at")
            if deleted_at < 0:
                raise ValueError("deleted_at must be >= 0")
            if deleted_at > 18446744073709551615:
                raise ValueError("deleted_at must be <= 18446744073709551615")

        enabled = d.pop("enabled")
        if not isinstance(enabled, bool):
            raise TypeError("Expected a boolean for enabled")

        etag = d.pop("etag")
        if not isinstance(etag, str):
            raise TypeError("Expected a string for etag")

        group = _parse_group(d.pop("group"))

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        idp_subject = _parse_idp_subject(d.pop("idp_subject"))

        labels = RotatedKeyViewLabels.from_dict(d.pop("labels"))

        minted_by = _parse_minted_by(d.pop("minted_by"))

        minted_via = _parse_minted_via(d.pop("minted_via"))

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        origin = d.pop("origin")

        revocation = _parse_revocation(d.pop("revocation"))

        rotation = KeyRotationView.from_dict(d.pop("rotation"))

        state = d.pop("state")
        if not isinstance(state, str):
            raise TypeError("Expected a string for state")

        allow_caller_credential = _parse_allow_caller_credential(d.pop("allow_caller_credential", UNSET))

        aud = _parse_aud(d.pop("aud", UNSET))

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        if not isinstance(expires_at, Unset) and expires_at is not None:
            if not isinstance(expires_at, int) or isinstance(expires_at, bool):
                raise TypeError("Expected an integer for expires_at")
            if expires_at < 0:
                raise ValueError("expires_at must be >= 0")
            if expires_at > 18446744073709551615:
                raise ValueError("expires_at must be <= 18446744073709551615")

        secret = _parse_secret(d.pop("secret", UNSET))

        token = _parse_token(d.pop("token", UNSET))

        if cls is RotatedKeyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            rotated_key_view = cls(
                admin,
                binding_mode,
                created_at,
                credentials,
                deleted_at,
                enabled,
                etag,
                group,
                id,
                idp_subject,
                labels,
                minted_by,
                minted_via,
                name,
                origin,
                revocation,
                rotation,
                state,
                allow_caller_credential,
                aud,
                expires_at,
                secret,
                token,
            )
        else:
            rotated_key_view = cls(
                admin=admin,
                binding_mode=binding_mode,
                created_at=created_at,
                credentials=credentials,
                deleted_at=deleted_at,
                enabled=enabled,
                etag=etag,
                group=group,
                id=id,
                idp_subject=idp_subject,
                labels=labels,
                minted_by=minted_by,
                minted_via=minted_via,
                name=name,
                origin=origin,
                revocation=revocation,
                rotation=rotation,
                state=state,
                allow_caller_credential=allow_caller_credential,
                aud=aud,
                expires_at=expires_at,
                secret=secret,
                token=token,
            )

        additional_properties: dict[str, Any] = {}
        for prop_name, prop_dict in d.items():
            if isinstance(prop_name, str) and prop_name.startswith("allowed_"):
                additional_property = _parse_additional_property(prop_dict)

                additional_properties[prop_name] = additional_property
            else:
                additional_properties[prop_name] = prop_dict

        rotated_key_view.additional_properties = additional_properties
        return rotated_key_view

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
from ..models.key_admin_view import KeyAdminView
from ..models.key_credential_view import KeyCredentialView
from ..models.key_revocation_view import KeyRevocationView
from ..models.key_rotation_view import KeyRotationView
from ..models.rotated_key_view_labels import RotatedKeyViewLabels
