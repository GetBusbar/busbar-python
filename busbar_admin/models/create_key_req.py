from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_key_req_labels import CreateKeyReqLabels


T = TypeVar("T", bound="CreateKeyReq")


def _parse_allowed_pools(data: object) -> list[str] | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    try:
        if isinstance(data, list):
            allowed_pools_type_0 = cast("list[str]", data)

            return allowed_pools_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    raise ValueError("Invalid value for allowed_pools")


@_attrs_define(repr=False)
class CreateKeyReq:
    """`POST /keys` body (1.5.0 signed-token keys): PURE AUTH + a signed expiring token. A minted
    key is a busbar-signed `{sub, exp, kid}` token, returned ONCE. No rpm/tpm/budget on a key - all
    enforcement flows through the bound `group`. `#[serde(deny_unknown_fields)]` so the removed
    1.4.x fields (max_budget_cents/rpm_limit/tpm_limit/budget_period) fail loudly.

        Attributes:
            name (str):
            group (None | str | Unset): The `groups:` bucket this key binds to (at most one). A key with NO group is authed
                +
                unlimited (access only). If the named group EXISTS, the key binds to it. If it does NOT
                exist, the mint 400s UNLESS `parent` is given, in which case it is AUTO-PROVISIONED as a leaf under
                `parent` (self-service; see `parent`).
            parent (None | str | Unset): AUTO-PROVISION target: the EXISTING parent group under which to create
                `group` as a leaf when `group` does not yet exist: the first-self-mint materialization of a
                `user:<sub>` personal budget bucket. The new leaf's limits come from the nearest-ancestor
                `child_default` template (inherit-only when none up the chain), created through the same
                validate-at-the-door path as `POST /groups`. If `group` ALREADY exists, `parent` must equal
                its actual parent (else 409); a mint never re-homes an existing group. Ignored when `group`
                is absent (a key with no group has nothing to provision).
            allowed_pools (list[str] | None | Unset): Pools this key may target. OMITTED = ALL pools; an explicit `[]` = NO
                pools.
            labels (CreateKeyReqLabels | Unset): Optional mint-time labels echoed onto this key's metric series; never
                interpreted by
                enforcement.
            expires_in (None | str | Unset): Token lifetime as a duration string (`7d`, `24h`, `30m`, `3600s`) - the token's
                `exp` is
                `now + expires_in`. Mutually exclusive with `expires_at`. Absent (and no `expires_at`) => a
                sane long default (see `DEFAULT_KEY_TTL_SECS`).
            expires_at (int | None | Unset): Token expiry as an absolute Unix-seconds timestamp. Mutually exclusive with
                `expires_in`.
            audience (None | str | Unset): Optional exact resource audience for this bearer; omitted preserves ordinary key
                tokens.
            issue_aws_credential (bool | Unset): When true, ALSO issue an AWS-style access-key-id + secret access key (the
                MinIO/S3-compatible
                model) so a Bedrock-SDK client can authenticate via inbound SigV4. Both are returned ONCE. Default: False.
    """

    name: str

    group: None | str | Unset = UNSET

    parent: None | str | Unset = UNSET

    allowed_pools: list[str] | None | Unset = UNSET

    labels: CreateKeyReqLabels | Unset = UNSET

    expires_in: None | str | Unset = UNSET

    expires_at: int | None | Unset = UNSET

    audience: None | str | Unset = UNSET

    issue_aws_credential: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        allowed_pools: list[str] | None | Unset
        if isinstance(self.allowed_pools, Unset):
            allowed_pools = UNSET
        else:
            allowed_pools = self.allowed_pools

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        expires_in: None | str | Unset
        if isinstance(self.expires_in, Unset):
            expires_in = UNSET
        else:
            expires_in = self.expires_in

        expires_at: int | None | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        audience: None | str | Unset
        if isinstance(self.audience, Unset):
            audience = UNSET
        else:
            audience = self.audience

        issue_aws_credential = self.issue_aws_credential

        field_dict: dict[str, Any] = {
            "name": name,
        }
        if not isinstance(group, Unset):
            field_dict["group"] = group
        if not isinstance(parent, Unset):
            field_dict["parent"] = parent
        if not isinstance(allowed_pools, Unset):
            field_dict["allowed_pools"] = allowed_pools
        if not isinstance(labels, Unset):
            field_dict["labels"] = labels
        if not isinstance(expires_in, Unset):
            field_dict["expires_in"] = expires_in
        if not isinstance(expires_at, Unset):
            field_dict["expires_at"] = expires_at
        if not isinstance(audience, Unset):
            field_dict["audience"] = audience
        if not isinstance(issue_aws_credential, Unset):
            field_dict["issue_aws_credential"] = issue_aws_credential

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CreateKeyReq.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")

        group = cast("None | str | Unset", d.pop("group", UNSET))

        parent = cast("None | str | Unset", d.pop("parent", UNSET))

        allowed_pools = _parse_allowed_pools(d.pop("allowed_pools", UNSET))

        _labels = d.pop("labels", UNSET)
        labels: CreateKeyReqLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = CreateKeyReqLabels.from_dict(_labels)

        expires_in = cast("None | str | Unset", d.pop("expires_in", UNSET))

        expires_at = cast("int | None | Unset", d.pop("expires_at", UNSET))

        audience = cast("None | str | Unset", d.pop("audience", UNSET))

        issue_aws_credential = d.pop("issue_aws_credential", UNSET)

        if d:
            raise ValueError("Unexpected fields for CreateKeyReq")
        if cls is CreateKeyReq:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            create_key_req = cls(
                name,
                group,
                parent,
                allowed_pools,
                labels,
                expires_in,
                expires_at,
                audience,
                issue_aws_credential,
            )
        else:
            create_key_req = cls(
                name=name,
                group=group,
                parent=parent,
                allowed_pools=allowed_pools,
                labels=labels,
                expires_in=expires_in,
                expires_at=expires_at,
                audience=audience,
                issue_aws_credential=issue_aws_credential,
            )

        return create_key_req


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.create_key_req_labels import CreateKeyReqLabels
