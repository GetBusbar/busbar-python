from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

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

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.checkpoint_seq, int) or isinstance(self.checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if self.checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if self.checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")
        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.checkpoint_seq, int) or isinstance(self.checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if self.checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if self.checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")
        checkpoint_seq = self.checkpoint_seq

        if not isinstance(self.node, int) or isinstance(self.node, bool):
            raise TypeError("Expected an integer for node")
        if self.node < 0:
            raise ValueError("node must be >= 0")
        if self.node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")
        node = self.node

        if not isinstance(self.wall, int) or isinstance(self.wall, bool):
            raise TypeError("Expected an integer for wall")
        if self.wall < 0:
            raise ValueError("wall must be >= 0")
        if self.wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")
        wall = self.wall

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["checkpoint_seq"] = checkpoint_seq
        field_dict["node"] = node
        field_dict["wall"] = wall

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("VerifySince.from_dict requires a mapping")
        d = dict(src_dict)
        checkpoint_seq = d.pop("checkpoint_seq")
        if not isinstance(checkpoint_seq, int) or isinstance(checkpoint_seq, bool):
            raise TypeError("Expected an integer for checkpoint_seq")
        if checkpoint_seq < 0:
            raise ValueError("checkpoint_seq must be >= 0")
        if checkpoint_seq > 18446744073709551615:
            raise ValueError("checkpoint_seq must be <= 18446744073709551615")

        node = d.pop("node")
        if not isinstance(node, int) or isinstance(node, bool):
            raise TypeError("Expected an integer for node")
        if node < 0:
            raise ValueError("node must be >= 0")
        if node > 18446744073709551615:
            raise ValueError("node must be <= 18446744073709551615")

        wall = d.pop("wall")
        if not isinstance(wall, int) or isinstance(wall, bool):
            raise TypeError("Expected an integer for wall")
        if wall < 0:
            raise ValueError("wall must be >= 0")
        if wall > 18446744073709551615:
            raise ValueError("wall must be <= 18446744073709551615")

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
