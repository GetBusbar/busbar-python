from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

T = TypeVar("T", bound="CommitUpgradeView")


@_attrs_define(repr=False)
class CommitUpgradeView:
    """`POST /commit-upgrade`'s answer: the committed release and the journal record that seals it.

    Attributes:
        committed (str):
        committed_at (int): The arrival second.
        hash_ (str): The record's chain hash.
        seq (int): The record's position on the node journal.
    """

    committed: str

    committed_at: int

    hash_: str

    seq: int

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.committed_at, int) or isinstance(self.committed_at, bool):
            raise TypeError("Expected an integer for committed_at")
        if self.committed_at < 0:
            raise ValueError("committed_at must be >= 0")
        if self.committed_at > 18446744073709551615:
            raise ValueError("committed_at must be <= 18446744073709551615")
        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        committed = self.committed

        if not isinstance(self.committed_at, int) or isinstance(self.committed_at, bool):
            raise TypeError("Expected an integer for committed_at")
        if self.committed_at < 0:
            raise ValueError("committed_at must be >= 0")
        if self.committed_at > 18446744073709551615:
            raise ValueError("committed_at must be <= 18446744073709551615")
        committed_at = self.committed_at

        hash_ = self.hash_

        if not isinstance(self.seq, int) or isinstance(self.seq, bool):
            raise TypeError("Expected an integer for seq")
        if self.seq < 0:
            raise ValueError("seq must be >= 0")
        if self.seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")
        seq = self.seq

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["committed"] = committed
        field_dict["committed_at"] = committed_at
        field_dict["hash"] = hash_
        field_dict["seq"] = seq

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("CommitUpgradeView.from_dict requires a mapping")
        d = dict(src_dict)
        committed = d.pop("committed")
        if not isinstance(committed, str):
            raise TypeError("Expected a string for committed")

        committed_at = d.pop("committed_at")
        if not isinstance(committed_at, int) or isinstance(committed_at, bool):
            raise TypeError("Expected an integer for committed_at")
        if committed_at < 0:
            raise ValueError("committed_at must be >= 0")
        if committed_at > 18446744073709551615:
            raise ValueError("committed_at must be <= 18446744073709551615")

        hash_ = d.pop("hash")
        if not isinstance(hash_, str):
            raise TypeError("Expected a string for hash")

        seq = d.pop("seq")
        if not isinstance(seq, int) or isinstance(seq, bool):
            raise TypeError("Expected an integer for seq")
        if seq < 0:
            raise ValueError("seq must be >= 0")
        if seq > 18446744073709551615:
            raise ValueError("seq must be <= 18446744073709551615")

        if cls is CommitUpgradeView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            commit_upgrade_view = cls(
                committed,
                committed_at,
                hash_,
                seq,
            )
        else:
            commit_upgrade_view = cls(
                committed=committed,
                committed_at=committed_at,
                hash_=hash_,
                seq=seq,
            )

        if d or cls is not CommitUpgradeView:
            commit_upgrade_view.additional_properties = d
        return commit_upgrade_view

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
