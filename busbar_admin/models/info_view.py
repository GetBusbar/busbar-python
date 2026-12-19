from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.build_info import BuildInfo
    from ..models.engine_identity_proof import EngineIdentityProof
    from ..models.info_crypto import InfoCrypto
    from ..models.info_readiness import InfoReadiness
    from ..models.info_warning import InfoWarning


T = TypeVar("T", bound="InfoView")


def _parse_config_digest(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for config_digest")
    return cast("None | str", data)


def _parse_incarnation(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for incarnation")
    return cast("None | str", data)


def _parse_started_at_ms(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for started_at_ms")
    return cast("int | None", data)


def _parse_deployment_id(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for deployment_id")
    return cast("None | str | Unset", data)


def _parse_engine_identity(data: object) -> EngineIdentityProof | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "identity" in data
            and "public_key" in data
            and "observed_at_ms" in data
            and "signature" in data
        ):
            engine_identity_type_0 = EngineIdentityProof.from_dict(data)

            return engine_identity_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for engine_identity") from _last_err
    raise ValueError("Invalid value for engine_identity")


def _parse_node_id(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for node_id")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class InfoView:
    """`GET /api/v1/admin/info`: this node's identity (ADMIN-API-1.6 §10.1), the admin API
    revision it serves and the compiled-in build proof. Every admin credential reads it, so it names
    no topology and no process-local counter: node lease rows are the `core/process` view `nodes`,
    counts come from `/kinds`, and the `/kinds` ETag is the discovery revision.

        Attributes:
            api_revision (int): The revision of the admin API document this engine serves: a small integer, raised by one
                in a release whose document changes shape (an operation, parameter, header, schema member,
                type or enum value is added; the API is frozen against removals and renames) and never
                moved between builds of one release. A client that
                needs something added at revision N checks `api_revision >= N`; an engine that omits this
                member predates revision 1. Description-only changes do not move it.
            build (BuildInfo): The compiled-in feature proof (`InfoView.build`): what this binary links, read from the
                binary,
                never from configuration, so a smaller build provably shows a smaller surface. No request content.
            config_digest (None | str): The digest of the effective configuration this generation runs: lowercase hex
                SHA-256 of
                the canonical (key-sorted) JSON of its sanitized configured view, where a secret is only
                its reference, never its value. The same on a reload of the same configuration, changed by
                a change to any section; equal to `GET /config` `config_digest` of the same generation.
                Null when the generation captured no configured view.
            config_generation (int): The durable config generation (ADMIN-API-1.6 6.1): advanced in the Store before every
                publication, so it never repeats across restarts. The ETag of every config resource is
                `"<deployment_id>.<config_generation>"`. This is not the per-process `config_version`
                counter that mutation responses carry; compare this one to learn whether the configuration
                changed.
            crypto (InfoCrypto): `InfoView.crypto` (ADMIN-API-1.6 §10.1, E-17): the one validated-mode answer, the same
                values `core/process` `state.crypto` serves.
            incarnation (None | str): This process's incarnation, the join-id term (`{node_id}.{incarnation}.{unit_key}`): a
                random 128-bit process generation, shared with the `/metrics` build_info series. Stable
                across configuration reloads; a new process draws a new one. Null when OS randomness failed;
                clients must not fabricate a restart identity.
            readiness (InfoReadiness): `InfoView.readiness`: this process's admission readiness from the source `GET
                /readyz` judges.
            started_at_ms (int | None): Epoch milliseconds of process start, or null if the start instant was never stamped.
                A
                changed value means a new process.
            version (str): busbar semantic version (`CARGO_PKG_VERSION`). Informational: clients negotiate on
                `/whoami.features` and discovery, never on this.
            warnings (list[InfoWarning]): Conditions an operator should know about this process, oldest first; empty
                normally.
            deployment_id (None | str | Unset): This deployment's identity (`dep_` + 32 hex, opaque): kept once in the
                Store, the same
                for every node and every restart. Absent only before the process has booted its Store.
            engine_identity (EngineIdentityProof | None | Unset): Proof of the identity this engine holds across restarts
                (ENGINE-IDENTITY-PROOF), signed on
                this read. `deployment_id` is a Store row: a memory Store draws a new one on every restart
                and any engine may state any value, so a client pins `engine_identity.identity` and accepts
                a changed `deployment_id` as the same engine only under the same proven identity. Absent
                when no `auth.signing_key` is configured (the engine has no identity to prove) or when
                `incarnation` is null (nothing binds the proof to this process).
            node_id (None | str | Unset): This process's node (`node_` + 16 hex, opaque): changes whenever a new writer
                takes over.
    """

    api_revision: int

    build: BuildInfo

    config_digest: None | str

    config_generation: int

    crypto: InfoCrypto

    incarnation: None | str

    readiness: InfoReadiness

    started_at_ms: int | None

    version: str

    warnings: list[InfoWarning]

    deployment_id: None | str | Unset = UNSET

    engine_identity: EngineIdentityProof | None | Unset = UNSET

    node_id: None | str | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.api_revision, int) or isinstance(self.api_revision, bool):
            raise TypeError("Expected an integer for api_revision")
        if self.api_revision < 1:
            raise ValueError("api_revision must be >= 1")
        if self.api_revision > 4294967295:
            raise ValueError("api_revision must be <= 4294967295")
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")
        if self.started_at_ms is not None:
            if not isinstance(self.started_at_ms, int) or isinstance(self.started_at_ms, bool):
                raise TypeError("Expected an integer for started_at_ms")
            if self.started_at_ms < 0:
                raise ValueError("started_at_ms must be >= 0")
            if self.started_at_ms > 18446744073709551615:
                raise ValueError("started_at_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.api_revision, int) or isinstance(self.api_revision, bool):
            raise TypeError("Expected an integer for api_revision")
        if self.api_revision < 1:
            raise ValueError("api_revision must be >= 1")
        if self.api_revision > 4294967295:
            raise ValueError("api_revision must be <= 4294967295")
        api_revision = self.api_revision

        build = self.build.to_dict()

        config_digest: None | str
        config_digest = self.config_digest

        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if self.config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")
        config_generation = self.config_generation

        crypto = self.crypto.to_dict()

        incarnation: None | str
        incarnation = self.incarnation

        readiness = self.readiness.to_dict()

        if self.started_at_ms is not None:
            if not isinstance(self.started_at_ms, int) or isinstance(self.started_at_ms, bool):
                raise TypeError("Expected an integer for started_at_ms")
            if self.started_at_ms < 0:
                raise ValueError("started_at_ms must be >= 0")
            if self.started_at_ms > 18446744073709551615:
                raise ValueError("started_at_ms must be <= 18446744073709551615")
        started_at_ms: int | None
        started_at_ms = self.started_at_ms

        version = self.version

        warnings = [warnings_item_data.to_dict() for warnings_item_data in self.warnings]

        deployment_id: None | str | Unset
        if isinstance(self.deployment_id, Unset):
            deployment_id = UNSET
        else:
            deployment_id = self.deployment_id

        engine_identity: dict[str, Any] | None | Unset
        if isinstance(self.engine_identity, Unset):
            engine_identity = UNSET
        elif isinstance(self.engine_identity, EngineIdentityProof):
            engine_identity = self.engine_identity.to_dict()
        else:
            engine_identity = self.engine_identity

        node_id: None | str | Unset
        if isinstance(self.node_id, Unset):
            node_id = UNSET
        else:
            node_id = self.node_id

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["api_revision"] = api_revision
        field_dict["build"] = build
        field_dict["config_digest"] = config_digest
        field_dict["config_generation"] = config_generation
        field_dict["crypto"] = crypto
        field_dict["incarnation"] = incarnation
        field_dict["readiness"] = readiness
        field_dict["started_at_ms"] = started_at_ms
        field_dict["version"] = version
        field_dict["warnings"] = warnings
        if not isinstance(deployment_id, Unset):
            field_dict["deployment_id"] = deployment_id
        if not isinstance(engine_identity, Unset):
            field_dict["engine_identity"] = engine_identity
        if not isinstance(node_id, Unset):
            field_dict["node_id"] = node_id

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("InfoView.from_dict requires a mapping")
        d = dict(src_dict)
        api_revision = d.pop("api_revision")
        if not isinstance(api_revision, int) or isinstance(api_revision, bool):
            raise TypeError("Expected an integer for api_revision")
        if api_revision < 1:
            raise ValueError("api_revision must be >= 1")
        if api_revision > 4294967295:
            raise ValueError("api_revision must be <= 4294967295")

        build = BuildInfo.from_dict(d.pop("build"))

        config_digest = _parse_config_digest(d.pop("config_digest"))

        if isinstance(config_digest, str) and re.fullmatch("^[0-9a-f]{64}$", config_digest) is None:
            raise ValueError("Invalid value for config_digest")

        config_generation = d.pop("config_generation")
        if not isinstance(config_generation, int) or isinstance(config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if config_generation > 18446744073709551615:
            raise ValueError("config_generation must be <= 18446744073709551615")

        crypto = InfoCrypto.from_dict(d.pop("crypto"))

        incarnation = _parse_incarnation(d.pop("incarnation"))

        if isinstance(incarnation, str) and re.fullmatch("^[0-9a-f]{32}$", incarnation) is None:
            raise ValueError("Invalid value for incarnation")

        readiness = InfoReadiness.from_dict(d.pop("readiness"))

        started_at_ms = _parse_started_at_ms(d.pop("started_at_ms"))

        if started_at_ms is not None:
            if not isinstance(started_at_ms, int) or isinstance(started_at_ms, bool):
                raise TypeError("Expected an integer for started_at_ms")
            if started_at_ms < 0:
                raise ValueError("started_at_ms must be >= 0")
            if started_at_ms > 18446744073709551615:
                raise ValueError("started_at_ms must be <= 18446744073709551615")

        version = d.pop("version")
        if not isinstance(version, str):
            raise TypeError("Expected a string for version")

        _warnings = d.pop("warnings")
        if not isinstance(_warnings, list):
            raise TypeError("Expected a list for warnings")
        warnings = [InfoWarning.from_dict(warnings_item_data) for warnings_item_data in _warnings]

        deployment_id = _parse_deployment_id(d.pop("deployment_id", UNSET))

        if isinstance(deployment_id, str) and re.fullmatch("^dep_[0-9a-f]{32}$", deployment_id) is None:
            raise ValueError("Invalid value for deployment_id")

        engine_identity = _parse_engine_identity(d.pop("engine_identity", UNSET))

        node_id = _parse_node_id(d.pop("node_id", UNSET))

        if isinstance(node_id, str) and re.fullmatch("^node_[0-9a-f]{16}$", node_id) is None:
            raise ValueError("Invalid value for node_id")

        if cls is InfoView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            info_view = cls(
                api_revision,
                build,
                config_digest,
                config_generation,
                crypto,
                incarnation,
                readiness,
                started_at_ms,
                version,
                warnings,
                deployment_id,
                engine_identity,
                node_id,
            )
        else:
            info_view = cls(
                api_revision=api_revision,
                build=build,
                config_digest=config_digest,
                config_generation=config_generation,
                crypto=crypto,
                incarnation=incarnation,
                readiness=readiness,
                started_at_ms=started_at_ms,
                version=version,
                warnings=warnings,
                deployment_id=deployment_id,
                engine_identity=engine_identity,
                node_id=node_id,
            )

        if d or cls is not InfoView:
            info_view.additional_properties = d
        return info_view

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
from ..models.build_info import BuildInfo
from ..models.engine_identity_proof import EngineIdentityProof
from ..models.info_crypto import InfoCrypto
from ..models.info_readiness import InfoReadiness
from ..models.info_warning import InfoWarning
