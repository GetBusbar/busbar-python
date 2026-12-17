from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.trust_reverify import TrustReverify
    from ..models.trust_standing import TrustStanding


T = TypeVar("T", bound="CoreStateTrust")


@_attrs_define(repr=False)
class CoreStateTrust:
    """The `core/trust` `state` (r3 §3.4).

    Attributes:
        generation (str): The trust registry generation, as a decimal string.
        reverify (TrustReverify):
        standing (TrustStanding):
    """

    generation: str

    reverify: TrustReverify

    standing: TrustStanding

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        generation = self.generation

        reverify = self.reverify.to_dict()

        standing = self.standing.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["generation"] = generation
        field_dict["reverify"] = reverify
        field_dict["standing"] = standing

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CoreStateTrust.from_dict requires a mapping")
        d = dict(src_dict)
        generation = d.pop("generation")
        if not isinstance(generation, str):
            raise TypeError("Expected a string for generation")

        reverify = TrustReverify.from_dict(d.pop("reverify"))

        standing = TrustStanding.from_dict(d.pop("standing"))

        if cls is CoreStateTrust:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            core_state_trust = cls(
                generation,
                reverify,
                standing,
            )
        else:
            core_state_trust = cls(
                generation=generation,
                reverify=reverify,
                standing=standing,
            )

        if d or cls is not CoreStateTrust:
            core_state_trust.additional_properties = d
        return core_state_trust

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
from ..models.trust_reverify import TrustReverify
from ..models.trust_standing import TrustStanding
