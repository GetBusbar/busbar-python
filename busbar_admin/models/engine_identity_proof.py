from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="EngineIdentityProof")


@_attrs_define(repr=False)
class EngineIdentityProof:
    """`InfoView.engine_identity`: an Ed25519 proof under the engine identity key, derived from the
    configured `auth.signing_key` alone (seed = SHA-256 of `busbar/engine-identity/v1` followed by
    the 32-byte secret), so it is the same for every restart, every node sharing the key and a
    wiped Store, and rotating `auth.signing_key` changes it. A client verifies `signature` with
    `public_key` over the statement, checks `identity` is the SHA-256 of `public_key`, and that the
    statement's values are the ones this `/info` read carries.

        Attributes:
            identity (str): The identity a client pins: lowercase hex SHA-256 of the raw 32-byte `public_key`.
            observed_at_ms (int): Epoch milliseconds at which this proof was signed: one clock reading for this `/info`
                read.
                A client refuses a proof not newer than the last one it accepted.
            public_key (str): The engine identity key's raw 32-byte Ed25519 public key, lowercase hex.
            signature (str): The 64-byte Ed25519 signature, lowercase hex, over the UTF-8 statement
                `busbar-engine-identity/v1\\n{deployment_id}\\n{node_id}\\n{incarnation}\\n{
                observed_at_ms}`:
                the values of this `/info` read, an absent `deployment_id` or `node_id` written empty,
                `observed_at_ms` in decimal, no trailing newline.
    """

    identity: str

    observed_at_ms: int

    public_key: str

    signature: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.observed_at_ms, int) or isinstance(self.observed_at_ms, bool):
            raise TypeError("Expected an integer for observed_at_ms")
        if self.observed_at_ms < 0:
            raise ValueError("observed_at_ms must be >= 0")
        if self.observed_at_ms > 18446744073709551615:
            raise ValueError("observed_at_ms must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        identity = self.identity

        if not isinstance(self.observed_at_ms, int) or isinstance(self.observed_at_ms, bool):
            raise TypeError("Expected an integer for observed_at_ms")
        if self.observed_at_ms < 0:
            raise ValueError("observed_at_ms must be >= 0")
        if self.observed_at_ms > 18446744073709551615:
            raise ValueError("observed_at_ms must be <= 18446744073709551615")
        observed_at_ms = self.observed_at_ms

        public_key = self.public_key

        signature = self.signature

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["identity"] = identity
        field_dict["observed_at_ms"] = observed_at_ms
        field_dict["public_key"] = public_key
        field_dict["signature"] = signature

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("EngineIdentityProof.from_dict requires a mapping")
        d = dict(src_dict)
        identity = d.pop("identity")
        if not isinstance(identity, str):
            raise TypeError("Expected a string for identity")
        if re.fullmatch("^[0-9a-f]{64}$", identity) is None:
            raise ValueError("Invalid value for identity")

        observed_at_ms = d.pop("observed_at_ms")
        if not isinstance(observed_at_ms, int) or isinstance(observed_at_ms, bool):
            raise TypeError("Expected an integer for observed_at_ms")
        if observed_at_ms < 0:
            raise ValueError("observed_at_ms must be >= 0")
        if observed_at_ms > 18446744073709551615:
            raise ValueError("observed_at_ms must be <= 18446744073709551615")

        public_key = d.pop("public_key")
        if not isinstance(public_key, str):
            raise TypeError("Expected a string for public_key")
        if re.fullmatch("^[0-9a-f]{64}$", public_key) is None:
            raise ValueError("Invalid value for public_key")

        signature = d.pop("signature")
        if not isinstance(signature, str):
            raise TypeError("Expected a string for signature")
        if re.fullmatch("^[0-9a-f]{128}$", signature) is None:
            raise ValueError("Invalid value for signature")

        if cls is EngineIdentityProof:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            engine_identity_proof = cls(
                identity,
                observed_at_ms,
                public_key,
                signature,
            )
        else:
            engine_identity_proof = cls(
                identity=identity,
                observed_at_ms=observed_at_ms,
                public_key=public_key,
                signature=signature,
            )

        if d or cls is not EngineIdentityProof:
            engine_identity_proof.additional_properties = d
        return engine_identity_proof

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
