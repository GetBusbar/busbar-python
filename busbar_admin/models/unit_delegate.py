from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="UnitDelegate")


def _parse_audience(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for audience")
    return cast("None | str", data)


def _parse_ceiling(data: object) -> int | None:
    if data is None:
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for ceiling")
    return cast("int | None", data)


@_attrs_define(repr=False)
class UnitDelegate:
    """The delegated token a unit was admitted on, as its record sealed it: the token is never kept,
    only its claims. Its scopes are bound by `scope_digest`, the `sc_digest` of the token's
    `credential.delegate` mint row.

        Attributes:
            audience (None | str): The audience the token is bound to, if any.
            ceiling (int | None): The token's own spend ceiling in micros, if any.
            chain (list[str]): The ancestor token ids, outermost first; empty when a stored key minted it.
            exp (int): The token's expiry, Unix seconds.
            id (str): The token id (`dt_...`).
            scope_digest (str): SHA-256 over the token's canonical scopes, lowercase hex.
    """

    audience: None | str

    ceiling: int | None

    chain: list[str]

    exp: int

    id: str

    scope_digest: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if self.ceiling is not None:
            if not isinstance(self.ceiling, int) or isinstance(self.ceiling, bool):
                raise TypeError("Expected an integer for ceiling")
            if self.ceiling < 0:
                raise ValueError("ceiling must be >= 0")
            if self.ceiling > 18446744073709551615:
                raise ValueError("ceiling must be <= 18446744073709551615")
        if not isinstance(self.exp, int) or isinstance(self.exp, bool):
            raise TypeError("Expected an integer for exp")
        if self.exp < 0:
            raise ValueError("exp must be >= 0")
        if self.exp > 18446744073709551615:
            raise ValueError("exp must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        audience: None | str
        audience = self.audience

        if self.ceiling is not None:
            if not isinstance(self.ceiling, int) or isinstance(self.ceiling, bool):
                raise TypeError("Expected an integer for ceiling")
            if self.ceiling < 0:
                raise ValueError("ceiling must be >= 0")
            if self.ceiling > 18446744073709551615:
                raise ValueError("ceiling must be <= 18446744073709551615")
        ceiling: int | None
        ceiling = self.ceiling

        chain = self.chain

        if not isinstance(self.exp, int) or isinstance(self.exp, bool):
            raise TypeError("Expected an integer for exp")
        if self.exp < 0:
            raise ValueError("exp must be >= 0")
        if self.exp > 18446744073709551615:
            raise ValueError("exp must be <= 18446744073709551615")
        exp = self.exp

        id = self.id

        scope_digest = self.scope_digest

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["audience"] = audience
        field_dict["ceiling"] = ceiling
        field_dict["chain"] = chain
        field_dict["exp"] = exp
        field_dict["id"] = id
        field_dict["scope_digest"] = scope_digest

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UnitDelegate.from_dict requires a mapping")
        d = dict(src_dict)

        audience = _parse_audience(d.pop("audience"))

        ceiling = _parse_ceiling(d.pop("ceiling"))

        if ceiling is not None:
            if not isinstance(ceiling, int) or isinstance(ceiling, bool):
                raise TypeError("Expected an integer for ceiling")
            if ceiling < 0:
                raise ValueError("ceiling must be >= 0")
            if ceiling > 18446744073709551615:
                raise ValueError("ceiling must be <= 18446744073709551615")

        _chain = d.pop("chain")
        if not isinstance(_chain, list):
            raise TypeError("Expected a list for chain")
        if not all(isinstance(item, str) for item in _chain):
            raise TypeError("Invalid list element for chain")
        chain = cast("list[str]", _chain)

        exp = d.pop("exp")
        if not isinstance(exp, int) or isinstance(exp, bool):
            raise TypeError("Expected an integer for exp")
        if exp < 0:
            raise ValueError("exp must be >= 0")
        if exp > 18446744073709551615:
            raise ValueError("exp must be <= 18446744073709551615")

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        scope_digest = d.pop("scope_digest")
        if not isinstance(scope_digest, str):
            raise TypeError("Expected a string for scope_digest")

        if cls is UnitDelegate:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            unit_delegate = cls(
                audience,
                ceiling,
                chain,
                exp,
                id,
                scope_digest,
            )
        else:
            unit_delegate = cls(
                audience=audience,
                ceiling=ceiling,
                chain=chain,
                exp=exp,
                id=id,
                scope_digest=scope_digest,
            )

        if d or cls is not UnitDelegate:
            unit_delegate.additional_properties = d
        return unit_delegate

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
