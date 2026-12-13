from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.verify_since import VerifySince


T = TypeVar("T", bound="VerifyView")


def _parse_since(data: object) -> None | VerifySince:
    if data is None:
        return data
    try:
        if isinstance(data, dict):
            since_type_0 = VerifySince.from_dict(data)

            return since_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    raise ValueError("Invalid value for since")


@_attrs_define(repr=False)
class VerifyView:
    """`GET /verify`: everything that has to be true of this node's ledger, checked. A failed
    verification is still a `200`; `ok` is the answer.

        Attributes:
            checkpoints (int): How many sealed checkpoints the node holds.
            since (None | VerifySince): The checkpoint the book was verified against (the last sealed one); null when none
                is sealed.
            book_verified (bool): Whether the book as it stands was measured against `since` (false with no checkpoint, or a
                node that binds no book).
            findings (list[str]): Each thing verification found, in words: a checkpoint edited after it was sealed, a node
                sequence that went backwards, a balance out of identity, a sealed balance no longer in the
                book, a closed window that moved, a balance whose counts the rate card refused to price.
            identity_holds (bool): Whether the ledger's postings reconcile with the previous release's rows.
            discrepancies (int): How many rows do not reconcile (`GET /ledger/reconciliation` names them).
            ok (bool): True when there is no finding and the identity holds.
    """

    checkpoints: int

    since: None | VerifySince

    book_verified: bool

    findings: list[str]

    identity_holds: bool

    discrepancies: int

    ok: bool

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checkpoints = self.checkpoints

        since: dict[str, Any] | None
        if isinstance(self.since, VerifySince):
            since = self.since.to_dict()
        else:
            since = self.since

        book_verified = self.book_verified

        findings = self.findings

        identity_holds = self.identity_holds

        discrepancies = self.discrepancies

        ok = self.ok

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["checkpoints"] = checkpoints
        field_dict["since"] = since
        field_dict["book_verified"] = book_verified
        field_dict["findings"] = findings
        field_dict["identity_holds"] = identity_holds
        field_dict["discrepancies"] = discrepancies
        field_dict["ok"] = ok

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("VerifyView.from_dict requires a mapping")
        d = dict(src_dict)
        checkpoints = d.pop("checkpoints")

        since = _parse_since(d.pop("since"))

        book_verified = d.pop("book_verified")

        findings = cast("list[str]", d.pop("findings"))

        identity_holds = d.pop("identity_holds")

        discrepancies = d.pop("discrepancies")

        ok = d.pop("ok")

        if cls is VerifyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            verify_view = cls(
                checkpoints,
                since,
                book_verified,
                findings,
                identity_holds,
                discrepancies,
                ok,
            )
        else:
            verify_view = cls(
                checkpoints=checkpoints,
                since=since,
                book_verified=book_verified,
                findings=findings,
                identity_holds=identity_holds,
                discrepancies=discrepancies,
                ok=ok,
            )

        if d or cls is not VerifyView:
            verify_view.additional_properties = d
        return verify_view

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
from ..models.verify_since import VerifySince
