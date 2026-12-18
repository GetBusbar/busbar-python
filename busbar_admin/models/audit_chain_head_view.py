from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.audit_chain_signed_head import AuditChainSignedHead


T = TypeVar("T", bound="AuditChainHeadView")


def _parse_head(data: object) -> AuditChainSignedHead | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "seq" in data
            and "hash" in data
            and "signature" in data
            and "key_id" in data
            and "wall" in data
        ):
            head_type_0 = AuditChainSignedHead.from_dict(data)

            return head_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for head") from _last_err
    raise ValueError("Invalid value for head")


@_attrs_define(repr=False)
class AuditChainHeadView:
    """`GET /audit/head`: where the audit record chain is now, and the recipe a verifier applies.

    Attributes:
        algorithm (str): The signature algorithm.
        head (AuditChainSignedHead | None): The tip, or null when the chain has sealed nothing (a true answer, not an
            error).
        next_seq (int): The position the NEXT record will take.
        recipe (str): The name of the published digest recipe.
        signature_domain (str): The signature domain-separation string.
    """

    algorithm: str

    head: AuditChainSignedHead | None

    next_seq: int

    recipe: str

    signature_domain: str

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.next_seq, int) or isinstance(self.next_seq, bool):
            raise TypeError("Expected an integer for next_seq")
        if self.next_seq < 0:
            raise ValueError("next_seq must be >= 0")
        if self.next_seq > 18446744073709551615:
            raise ValueError("next_seq must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        algorithm = self.algorithm

        head: dict[str, Any] | None
        if isinstance(self.head, AuditChainSignedHead):
            head = self.head.to_dict()
        else:
            head = self.head

        if not isinstance(self.next_seq, int) or isinstance(self.next_seq, bool):
            raise TypeError("Expected an integer for next_seq")
        if self.next_seq < 0:
            raise ValueError("next_seq must be >= 0")
        if self.next_seq > 18446744073709551615:
            raise ValueError("next_seq must be <= 18446744073709551615")
        next_seq = self.next_seq

        recipe = self.recipe

        signature_domain = self.signature_domain

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["algorithm"] = algorithm
        field_dict["head"] = head
        field_dict["next_seq"] = next_seq
        field_dict["recipe"] = recipe
        field_dict["signature_domain"] = signature_domain

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditChainHeadView.from_dict requires a mapping")
        d = dict(src_dict)
        algorithm = d.pop("algorithm")
        if not isinstance(algorithm, str):
            raise TypeError("Expected a string for algorithm")

        head = _parse_head(d.pop("head"))

        next_seq = d.pop("next_seq")
        if not isinstance(next_seq, int) or isinstance(next_seq, bool):
            raise TypeError("Expected an integer for next_seq")
        if next_seq < 0:
            raise ValueError("next_seq must be >= 0")
        if next_seq > 18446744073709551615:
            raise ValueError("next_seq must be <= 18446744073709551615")

        recipe = d.pop("recipe")
        if not isinstance(recipe, str):
            raise TypeError("Expected a string for recipe")

        signature_domain = d.pop("signature_domain")
        if not isinstance(signature_domain, str):
            raise TypeError("Expected a string for signature_domain")

        if cls is AuditChainHeadView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_chain_head_view = cls(
                algorithm,
                head,
                next_seq,
                recipe,
                signature_domain,
            )
        else:
            audit_chain_head_view = cls(
                algorithm=algorithm,
                head=head,
                next_seq=next_seq,
                recipe=recipe,
                signature_domain=signature_domain,
            )

        if d or cls is not AuditChainHeadView:
            audit_chain_head_view.additional_properties = d
        return audit_chain_head_view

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
from ..models.audit_chain_signed_head import AuditChainSignedHead
