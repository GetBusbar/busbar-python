from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.put_config_settings_config_settings_replacement_admin_tls_type_0 import (
        PutConfigSettingsConfigSettingsReplacementAdminTlsType0,
    )
    from ..models.put_config_settings_config_settings_replacement_advanced_type_0 import (
        PutConfigSettingsConfigSettingsReplacementAdvancedType0,
    )
    from ..models.put_config_settings_config_settings_replacement_health_type_0 import (
        PutConfigSettingsConfigSettingsReplacementHealthType0,
    )
    from ..models.put_config_settings_config_settings_replacement_limits_type_0 import (
        PutConfigSettingsConfigSettingsReplacementLimitsType0,
    )
    from ..models.put_config_settings_config_settings_replacement_routing_type_0 import (
        PutConfigSettingsConfigSettingsReplacementRoutingType0,
    )
    from ..models.put_config_settings_config_settings_replacement_security_type_0 import (
        PutConfigSettingsConfigSettingsReplacementSecurityType0,
    )
    from ..models.put_config_settings_config_settings_replacement_store_type_0 import (
        PutConfigSettingsConfigSettingsReplacementStoreType0,
    )
    from ..models.put_config_settings_config_settings_replacement_tls_type_0 import (
        PutConfigSettingsConfigSettingsReplacementTlsType0,
    )


T = TypeVar("T", bound="PutConfigSettingsConfigSettingsReplacement")


def _parse_admin_listen(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for admin_listen")
    return cast("None | str | Unset", data)


def _parse_admin_require_mtls(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for admin_require_mtls")
    return cast("bool | None | Unset", data)


def _parse_admin_tls(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdminTlsType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            admin_tls_type_0 = PutConfigSettingsConfigSettingsReplacementAdminTlsType0.from_dict(data)

            return admin_tls_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _admin_tls_type_1 = data
            if not isinstance(_admin_tls_type_1, list):
                raise TypeError("Expected a list for admin_tls_type_1")
            admin_tls_type_1 = cast("list[Any]", _admin_tls_type_1)

            return admin_tls_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for admin_tls") from _last_err
    raise ValueError("Invalid value for admin_tls")


def _parse_advanced(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdvancedType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            advanced_type_0 = PutConfigSettingsConfigSettingsReplacementAdvancedType0.from_dict(data)

            return advanced_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _advanced_type_1 = data
            if not isinstance(_advanced_type_1, list):
                raise TypeError("Expected a list for advanced_type_1")
            advanced_type_1 = cast("list[Any]", _advanced_type_1)

            return advanced_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for advanced") from _last_err
    raise ValueError("Invalid value for advanced")


def _parse_health(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementHealthType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            health_type_0 = PutConfigSettingsConfigSettingsReplacementHealthType0.from_dict(data)

            return health_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _health_type_1 = data
            if not isinstance(_health_type_1, list):
                raise TypeError("Expected a list for health_type_1")
            health_type_1 = cast("list[Any]", _health_type_1)

            return health_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for health") from _last_err
    raise ValueError("Invalid value for health")


def _parse_limits(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementLimitsType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            limits_type_0 = PutConfigSettingsConfigSettingsReplacementLimitsType0.from_dict(data)

            return limits_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _limits_type_1 = data
            if not isinstance(_limits_type_1, list):
                raise TypeError("Expected a list for limits_type_1")
            limits_type_1 = cast("list[Any]", _limits_type_1)

            return limits_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for limits") from _last_err
    raise ValueError("Invalid value for limits")


def _parse_listen(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for listen")
    return cast("None | str | Unset", data)


def _parse_routing(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementRoutingType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            routing_type_0 = PutConfigSettingsConfigSettingsReplacementRoutingType0.from_dict(data)

            return routing_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _routing_type_1 = data
            if not isinstance(_routing_type_1, list):
                raise TypeError("Expected a list for routing_type_1")
            routing_type_1 = cast("list[Any]", _routing_type_1)

            return routing_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for routing") from _last_err
    raise ValueError("Invalid value for routing")


def _parse_security(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementSecurityType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            security_type_0 = PutConfigSettingsConfigSettingsReplacementSecurityType0.from_dict(data)

            return security_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _security_type_1 = data
            if not isinstance(_security_type_1, list):
                raise TypeError("Expected a list for security_type_1")
            security_type_1 = cast("list[Any]", _security_type_1)

            return security_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for security") from _last_err
    raise ValueError("Invalid value for security")


def _parse_store(
    data: object,
) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementStoreType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            store_type_0 = PutConfigSettingsConfigSettingsReplacementStoreType0.from_dict(data)

            return store_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _store_type_1 = data
            if not isinstance(_store_type_1, list):
                raise TypeError("Expected a list for store_type_1")
            store_type_1 = cast("list[Any]", _store_type_1)

            return store_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for store") from _last_err
    raise ValueError("Invalid value for store")


def _parse_tls(data: object) -> list[Any] | None | PutConfigSettingsConfigSettingsReplacementTlsType0 | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            tls_type_0 = PutConfigSettingsConfigSettingsReplacementTlsType0.from_dict(data)

            return tls_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, list):
            _tls_type_1 = data
            if not isinstance(_tls_type_1, list):
                raise TypeError("Expected a list for tls_type_1")
            tls_type_1 = cast("list[Any]", _tls_type_1)

            return tls_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for tls") from _last_err
    raise ValueError("Invalid value for tls")


@_attrs_define(repr=False)
class PutConfigSettingsConfigSettingsReplacement:
    """Replace named root settings sections, merging omitted sections with the existing overlay. Null preserves a section.
    A mutable configuration stores changes through its configured Store; a locked configuration refuses changes. Listen,
    TLS and Store changes require restart. Unknown or retired fields, including persist, are refused. Nested section
    parsers and normal configuration validation remain authoritative.

        Attributes:
            admin_listen (None | str | Unset):
            admin_require_mtls (bool | None | Unset):
            admin_tls (list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdminTlsType0 | Unset): Admin listener
                TLS: cert and key SecretRefs, plus optional client_ca.
            advanced (list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdvancedType0 | Unset): Per-field
                AdvancedPatch; omitted or null members preserve their value.
            health (list[Any] | None | PutConfigSettingsConfigSettingsReplacementHealthType0 | Unset): Per-field
                HealthPatch; omitted or null members preserve their value.
            limits (list[Any] | None | PutConfigSettingsConfigSettingsReplacementLimitsType0 | Unset): Per-field
                LimitsPatch; omitted or null members preserve their value.
            listen (None | str | Unset):
            routing (list[Any] | None | PutConfigSettingsConfigSettingsReplacementRoutingType0 | Unset): Per-field
                RoutingPatch; omitted or null members preserve their value.
            security (list[Any] | None | PutConfigSettingsConfigSettingsReplacementSecurityType0 | Unset): Per-field
                SecurityPatch; omitted or null members preserve their value.
            store (list[Any] | None | PutConfigSettingsConfigSettingsReplacementStoreType0 | Unset): Store selection: module
                and module-owned settings; requires restart.
            tls (list[Any] | None | PutConfigSettingsConfigSettingsReplacementTlsType0 | Unset): Inbound TLS: cert and key
                SecretRefs, plus optional client_ca.
    """

    admin_listen: None | str | Unset = UNSET

    admin_require_mtls: bool | None | Unset = UNSET

    admin_tls: list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdminTlsType0 | Unset = UNSET

    advanced: list[Any] | None | PutConfigSettingsConfigSettingsReplacementAdvancedType0 | Unset = UNSET

    health: list[Any] | None | PutConfigSettingsConfigSettingsReplacementHealthType0 | Unset = UNSET

    limits: list[Any] | None | PutConfigSettingsConfigSettingsReplacementLimitsType0 | Unset = UNSET

    listen: None | str | Unset = UNSET

    routing: list[Any] | None | PutConfigSettingsConfigSettingsReplacementRoutingType0 | Unset = UNSET

    security: list[Any] | None | PutConfigSettingsConfigSettingsReplacementSecurityType0 | Unset = UNSET

    store: list[Any] | None | PutConfigSettingsConfigSettingsReplacementStoreType0 | Unset = UNSET

    tls: list[Any] | None | PutConfigSettingsConfigSettingsReplacementTlsType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        admin_listen: None | str | Unset
        if isinstance(self.admin_listen, Unset):
            admin_listen = UNSET
        else:
            admin_listen = self.admin_listen

        admin_require_mtls: bool | None | Unset
        if isinstance(self.admin_require_mtls, Unset):
            admin_require_mtls = UNSET
        else:
            admin_require_mtls = self.admin_require_mtls

        admin_tls: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.admin_tls, Unset):
            admin_tls = UNSET
        elif isinstance(self.admin_tls, PutConfigSettingsConfigSettingsReplacementAdminTlsType0):
            admin_tls = self.admin_tls.to_dict()
        else:
            admin_tls = self.admin_tls

        advanced: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.advanced, Unset):
            advanced = UNSET
        elif isinstance(self.advanced, PutConfigSettingsConfigSettingsReplacementAdvancedType0):
            advanced = self.advanced.to_dict()
        else:
            advanced = self.advanced

        health: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.health, Unset):
            health = UNSET
        elif isinstance(self.health, PutConfigSettingsConfigSettingsReplacementHealthType0):
            health = self.health.to_dict()
        else:
            health = self.health

        limits: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.limits, Unset):
            limits = UNSET
        elif isinstance(self.limits, PutConfigSettingsConfigSettingsReplacementLimitsType0):
            limits = self.limits.to_dict()
        else:
            limits = self.limits

        listen: None | str | Unset
        if isinstance(self.listen, Unset):
            listen = UNSET
        else:
            listen = self.listen

        routing: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.routing, Unset):
            routing = UNSET
        elif isinstance(self.routing, PutConfigSettingsConfigSettingsReplacementRoutingType0):
            routing = self.routing.to_dict()
        else:
            routing = self.routing

        security: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.security, Unset):
            security = UNSET
        elif isinstance(self.security, PutConfigSettingsConfigSettingsReplacementSecurityType0):
            security = self.security.to_dict()
        else:
            security = self.security

        store: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.store, Unset):
            store = UNSET
        elif isinstance(self.store, PutConfigSettingsConfigSettingsReplacementStoreType0):
            store = self.store.to_dict()
        else:
            store = self.store

        tls: dict[str, Any] | list[Any] | None | Unset
        if isinstance(self.tls, Unset):
            tls = UNSET
        elif isinstance(self.tls, PutConfigSettingsConfigSettingsReplacementTlsType0):
            tls = self.tls.to_dict()
        else:
            tls = self.tls

        field_dict: dict[str, Any] = {}
        if not isinstance(admin_listen, Unset):
            field_dict["admin_listen"] = admin_listen
        if not isinstance(admin_require_mtls, Unset):
            field_dict["admin_require_mtls"] = admin_require_mtls
        if not isinstance(admin_tls, Unset):
            field_dict["admin_tls"] = admin_tls
        if not isinstance(advanced, Unset):
            field_dict["advanced"] = advanced
        if not isinstance(health, Unset):
            field_dict["health"] = health
        if not isinstance(limits, Unset):
            field_dict["limits"] = limits
        if not isinstance(listen, Unset):
            field_dict["listen"] = listen
        if not isinstance(routing, Unset):
            field_dict["routing"] = routing
        if not isinstance(security, Unset):
            field_dict["security"] = security
        if not isinstance(store, Unset):
            field_dict["store"] = store
        if not isinstance(tls, Unset):
            field_dict["tls"] = tls

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutConfigSettingsConfigSettingsReplacement.from_dict requires a mapping")
        d = dict(src_dict)

        admin_listen = _parse_admin_listen(d.pop("admin_listen", UNSET))

        admin_require_mtls = _parse_admin_require_mtls(d.pop("admin_require_mtls", UNSET))

        admin_tls = _parse_admin_tls(d.pop("admin_tls", UNSET))

        advanced = _parse_advanced(d.pop("advanced", UNSET))

        health = _parse_health(d.pop("health", UNSET))

        limits = _parse_limits(d.pop("limits", UNSET))

        listen = _parse_listen(d.pop("listen", UNSET))

        routing = _parse_routing(d.pop("routing", UNSET))

        security = _parse_security(d.pop("security", UNSET))

        store = _parse_store(d.pop("store", UNSET))

        tls = _parse_tls(d.pop("tls", UNSET))

        if d:
            raise ValueError("Unexpected fields for PutConfigSettingsConfigSettingsReplacement")
        if cls is PutConfigSettingsConfigSettingsReplacement:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            put_config_settings_config_settings_replacement = cls(
                admin_listen,
                admin_require_mtls,
                admin_tls,
                advanced,
                health,
                limits,
                listen,
                routing,
                security,
                store,
                tls,
            )
        else:
            put_config_settings_config_settings_replacement = cls(
                admin_listen=admin_listen,
                admin_require_mtls=admin_require_mtls,
                admin_tls=admin_tls,
                advanced=advanced,
                health=health,
                limits=limits,
                listen=listen,
                routing=routing,
                security=security,
                store=store,
                tls=tls,
            )

        return put_config_settings_config_settings_replacement


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_config_settings_replacement_admin_tls_type_0 import (
    PutConfigSettingsConfigSettingsReplacementAdminTlsType0,
)
from ..models.put_config_settings_config_settings_replacement_advanced_type_0 import (
    PutConfigSettingsConfigSettingsReplacementAdvancedType0,
)
from ..models.put_config_settings_config_settings_replacement_health_type_0 import (
    PutConfigSettingsConfigSettingsReplacementHealthType0,
)
from ..models.put_config_settings_config_settings_replacement_limits_type_0 import (
    PutConfigSettingsConfigSettingsReplacementLimitsType0,
)
from ..models.put_config_settings_config_settings_replacement_routing_type_0 import (
    PutConfigSettingsConfigSettingsReplacementRoutingType0,
)
from ..models.put_config_settings_config_settings_replacement_security_type_0 import (
    PutConfigSettingsConfigSettingsReplacementSecurityType0,
)
from ..models.put_config_settings_config_settings_replacement_store_type_0 import (
    PutConfigSettingsConfigSettingsReplacementStoreType0,
)
from ..models.put_config_settings_config_settings_replacement_tls_type_0 import (
    PutConfigSettingsConfigSettingsReplacementTlsType0,
)
