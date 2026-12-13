from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NamedDefView")


@_attrs_define(repr=False)
class NamedDefView:
    """One definition in a named-definition map: the read shape of the generic named-map CRUD
    (`GET /api/v1/admin/identity-providers[/{name}]`, `GET /api/v1/admin/export[/{name}]`, and
    plane-owned named definitions).

    One view serves every section: plugin instances name their backing module, while plane-owned
    definitions can describe remote endpoints without a module. Kind-specific fields are
    `skip_serializing_if`-omitted for a section that has none. So `/export` serves exactly
    `{name, module, settings_keys}` while `/identity-providers` additionally carries its ceiling,
    and a new section adds fields here (additive) instead of a parallel view + a parallel handler.

    SECRETS ARE NEVER PROJECTED, by construction, and that claim covers the `settings:` bag too,
    which is why this view carries `settings_keys` and NOT the bag itself. A `token:` is a SECRET
    REFERENCE collapsed to a boolean, and the module's opaque settings are a bag an operator
    legitimately puts a credential VALUE in (an OIDC `client_secret`, a webhook `auth_header` value),
    so projecting it verbatim would hand every READ-ONLY admin credential the deployment's secrets
    through `GET /identity-providers/{name}` / `GET /export/{name}`. Projecting the KEY NAMES keeps
    the introspection the read surface exists for ("what is configured here?") with no field a value
    could ride out on: the same discipline `token_configured` already applies to the reference.

        Attributes:
            name (str): The instance NAME: the map key, and the token every reference site uses.
            settings_keys (list[str]): The KEY NAMES of the module's opaque settings bag, sorted, WITHOUT their values, the
                redacted projection of `settings:`. Operator/API-owned and never interpreted here, but also
                never a place a VALUE can leak from: a settings value may be a credential (see the type doc),
                and this surface is reachable at READ-ONLY admin scope. An empty bag ⇒ an empty list. The
                values are readable only where they are writable: the config file and the config overlay.
            module (str | Unset): The `module:` backing this plugin instance (a built-in name or signed-plugin name/alias).
                Omitted for definitions that do not instantiate a module, such as remote agents, and for
                an unparseable stored definition that has no string-valued module to project.
            max_admin_scope (None | str | Unset): `identity-providers` ONLY: the per-provider ADMIN CEILING (`read-only` |
                `full`). There is no
                `none` token: `Scope::parse_ceiling` rejects it, because a ceiling
                caps what a grant can reach and cannot express the absence of one.
                `None` ⇒ the definition names no ceiling, so the most restrictive default applies. Omitted
                entirely for a section that carries no ceiling.
            token_configured (bool | None | Unset): `identity-providers` ONLY: whether a `token:` secret REFERENCE is
                configured (the built-in
                `admin-tokens` operator credential). The reference itself is never projected.
            browser_login_configured (bool | None | Unset): `identity-providers` ONLY: whether a `browser_login:` block is
                configured, the presence that
                puts a button on the hosted login page.
            pin_mechanism (None | str | Unset): `agents` ONLY: which authenticity root this registration is pinned to
                (`jws_issuer_key` |
                `cert_spki` | `mtls` | `unpinned`). Projected because an operator scanning a registration
                list needs to SEE which entries have no root; a mechanism that could only be discovered by
                reading the config file is a mechanism nobody audits.
            fingerprint_pinned (bool | None | Unset): `agents` ONLY: whether an approved card FINGERPRINT is pinned yet. A
                registration with a
                root but no fingerprint is the normal state of a fresh entry awaiting approval, and it is
                the state an operator most needs to be able to see.
            reverify_ttl (None | str | Unset): `agents` ONLY: the re-verification cadence this registration carries, as
                written. The
                backend `url:` is deliberately NOT projected here: it is the real remote endpoint and is
                never client-visible.
            unparseable (None | str | Unset): Set ONLY on an entry that is STORED in the config overlay but could NOT be
                parsed into this
                section's typed config by this binary (a downgrade whose struct lost a field, a hand-edited
                overlay); the value is the parse error. Such an entry is dropped at every rebuild, so it is
                NOT live: `module`/`settings_keys` are the raw stored document's best-effort projection, not
                a resolved definition. Present so the drop is DISCOVERABLE here rather than only in a boot
                log line. Absent (and omitted from the body) for every live definition.
    """

    name: str

    settings_keys: list[str]

    module: str | Unset = UNSET

    max_admin_scope: None | str | Unset = UNSET

    token_configured: bool | None | Unset = UNSET

    browser_login_configured: bool | None | Unset = UNSET

    pin_mechanism: None | str | Unset = UNSET

    fingerprint_pinned: bool | None | Unset = UNSET

    reverify_ttl: None | str | Unset = UNSET

    unparseable: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        settings_keys = self.settings_keys

        module = self.module

        max_admin_scope: None | str | Unset
        if isinstance(self.max_admin_scope, Unset):
            max_admin_scope = UNSET
        else:
            max_admin_scope = self.max_admin_scope

        token_configured: bool | None | Unset
        if isinstance(self.token_configured, Unset):
            token_configured = UNSET
        else:
            token_configured = self.token_configured

        browser_login_configured: bool | None | Unset
        if isinstance(self.browser_login_configured, Unset):
            browser_login_configured = UNSET
        else:
            browser_login_configured = self.browser_login_configured

        pin_mechanism: None | str | Unset
        if isinstance(self.pin_mechanism, Unset):
            pin_mechanism = UNSET
        else:
            pin_mechanism = self.pin_mechanism

        fingerprint_pinned: bool | None | Unset
        if isinstance(self.fingerprint_pinned, Unset):
            fingerprint_pinned = UNSET
        else:
            fingerprint_pinned = self.fingerprint_pinned

        reverify_ttl: None | str | Unset
        if isinstance(self.reverify_ttl, Unset):
            reverify_ttl = UNSET
        else:
            reverify_ttl = self.reverify_ttl

        unparseable: None | str | Unset
        if isinstance(self.unparseable, Unset):
            unparseable = UNSET
        else:
            unparseable = self.unparseable

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["name"] = name
        field_dict["settings_keys"] = settings_keys
        if not isinstance(module, Unset):
            field_dict["module"] = module
        if not isinstance(max_admin_scope, Unset):
            field_dict["max_admin_scope"] = max_admin_scope
        if not isinstance(token_configured, Unset):
            field_dict["token_configured"] = token_configured
        if not isinstance(browser_login_configured, Unset):
            field_dict["browser_login_configured"] = browser_login_configured
        if not isinstance(pin_mechanism, Unset):
            field_dict["pin_mechanism"] = pin_mechanism
        if not isinstance(fingerprint_pinned, Unset):
            field_dict["fingerprint_pinned"] = fingerprint_pinned
        if not isinstance(reverify_ttl, Unset):
            field_dict["reverify_ttl"] = reverify_ttl
        if not isinstance(unparseable, Unset):
            field_dict["unparseable"] = unparseable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("NamedDefView.from_dict requires a mapping")
        d = dict(src_dict)
        name = d.pop("name")

        settings_keys = cast("list[str]", d.pop("settings_keys"))

        module = d.pop("module", UNSET)

        max_admin_scope = cast("None | str | Unset", d.pop("max_admin_scope", UNSET))

        token_configured = cast("bool | None | Unset", d.pop("token_configured", UNSET))

        browser_login_configured = cast("bool | None | Unset", d.pop("browser_login_configured", UNSET))

        pin_mechanism = cast("None | str | Unset", d.pop("pin_mechanism", UNSET))

        fingerprint_pinned = cast("bool | None | Unset", d.pop("fingerprint_pinned", UNSET))

        reverify_ttl = cast("None | str | Unset", d.pop("reverify_ttl", UNSET))

        unparseable = cast("None | str | Unset", d.pop("unparseable", UNSET))

        if cls is NamedDefView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            named_def_view = cls(
                name,
                settings_keys,
                module,
                max_admin_scope,
                token_configured,
                browser_login_configured,
                pin_mechanism,
                fingerprint_pinned,
                reverify_ttl,
                unparseable,
            )
        else:
            named_def_view = cls(
                name=name,
                settings_keys=settings_keys,
                module=module,
                max_admin_scope=max_admin_scope,
                token_configured=token_configured,
                browser_login_configured=browser_login_configured,
                pin_mechanism=pin_mechanism,
                fingerprint_pinned=fingerprint_pinned,
                reverify_ttl=reverify_ttl,
                unparseable=unparseable,
            )

        if d or cls is not NamedDefView:
            named_def_view.additional_properties = d
        return named_def_view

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
