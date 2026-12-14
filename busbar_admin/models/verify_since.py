from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VerifySince")


@_attrs_define(repr=False)
class VerifySince:
    """The checkpoint `verify` measured against.

    Attributes:
        checkpoint_seq (int):
        node (int):
        wall (int): When it was sealed, in whole seconds.
    """

    checkpoint_seq: int

    node: int

    wall: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checkpoint_seq = self.checkpoint_seq

        node = self.node

        wall = self.wall

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["checkpoint_seq"] = checkpoint_seq
        field_dict["node"] = node
        field_dict["wall"] = wall

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("VerifySince.from_dict requires a mapping")
        d = dict(src_dict)
        checkpoint_seq = d.pop("checkpoint_seq")
        if not isinstance(checkpoint_seq, int) or isinstance(checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")

        wall = d.pop("wall")
        if not isinstance(wall, int) or isinstance(wall, bool):
            raise TypeError("Expected an integer for wall")

        if cls is VerifySince:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            verify_since = cls(
                checkpoint_seq,
                node,
                wall,
            )
        else:
            verify_since = cls(
                checkpoint_seq=checkpoint_seq,
                node=node,
                wall=wall,
            )

        if d or cls is not VerifySince:
            verify_since.additional_properties = d
        return verify_since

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
