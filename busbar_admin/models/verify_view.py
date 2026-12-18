from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.verify_since import VerifySince


T = TypeVar("T", bound="VerifyView")


def _parse_since(data: object) -> None | VerifySince:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "checkpoint_seq" in data and "node" in data and "wall" in data:
            since_type_0 = VerifySince.from_dict(data)

            return since_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for since") from _last_err
    raise ValueError("Invalid value for since")


@_attrs_define(repr=False)
class VerifyView:
    """`GET /verify`: everything that has to be true of this node's ledger, checked. A failed
    verification is still a `200`; `ok` is the answer.

        Attributes:
            book_verified (bool): Not applicable on this release: no book is measured against a checkpoint, so always
                false. Kept for API stability.
            checkpoints (int): Not applicable on this release: no balance checkpoints are sealed (money is computed on
                every read as rate card x ledger), so always 0. Kept for API stability.
            discrepancies (int): Not applicable on this release: no rows are reconciled against a checkpoint, so always 0
                (`GET /ledger/reconciliation` lists none). Kept for API stability.
            findings (list[str]): Each thing verification found, in words: a ledger bucket whose counts the rate card
                refused
                to price, a journal record that did not verify at restart, a break in the amendment chain,
                or a retained or stored audit chain whose links, sequence or signatures do not verify.
            identity_holds (bool): Whether the ledger's postings reconcile with the previous release's rows.
            ok (bool): True when there is no finding and the identity holds.
            since (None | VerifySince): Not applicable on this release: no balance checkpoint is sealed to verify against,
                so
                always null. Kept for API stability.
    """

    book_verified: bool

    checkpoints: int

    discrepancies: int

    findings: list[str]

    identity_holds: bool

    ok: bool

    since: None | VerifySince

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.checkpoints, int) or isinstance(self.checkpoints, bool):
            raise TypeError("Expected an integer for checkpoints")
        if self.checkpoints < 0:
            raise ValueError("checkpoints must be >= 0")
        if self.checkpoints > 18446744073709551615:
            raise ValueError("checkpoints must be <= 18446744073709551615")
        if not isinstance(self.discrepancies, int) or isinstance(self.discrepancies, bool):
            raise TypeError("Expected an integer for discrepancies")
        if self.discrepancies < 0:
            raise ValueError("discrepancies must be >= 0")
        if self.discrepancies > 18446744073709551615:
            raise ValueError("discrepancies must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        book_verified = self.book_verified

        if not isinstance(self.checkpoints, int) or isinstance(self.checkpoints, bool):
            raise TypeError("Expected an integer for checkpoints")
        if self.checkpoints < 0:
            raise ValueError("checkpoints must be >= 0")
        if self.checkpoints > 18446744073709551615:
            raise ValueError("checkpoints must be <= 18446744073709551615")
        checkpoints = self.checkpoints

        if not isinstance(self.discrepancies, int) or isinstance(self.discrepancies, bool):
            raise TypeError("Expected an integer for discrepancies")
        if self.discrepancies < 0:
            raise ValueError("discrepancies must be >= 0")
        if self.discrepancies > 18446744073709551615:
            raise ValueError("discrepancies must be <= 18446744073709551615")
        discrepancies = self.discrepancies

        findings = self.findings

        identity_holds = self.identity_holds

        ok = self.ok

        since: dict[str, Any] | None
        if isinstance(self.since, VerifySince):
            since = self.since.to_dict()
        else:
            since = self.since

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["book_verified"] = book_verified
        field_dict["checkpoints"] = checkpoints
        field_dict["discrepancies"] = discrepancies
        field_dict["findings"] = findings
        field_dict["identity_holds"] = identity_holds
        field_dict["ok"] = ok
        field_dict["since"] = since

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("VerifyView.from_dict requires a mapping")
        d = dict(src_dict)
        book_verified = d.pop("book_verified")
        if not isinstance(book_verified, bool):
            raise TypeError("Expected a boolean for book_verified")

        checkpoints = d.pop("checkpoints")
        if not isinstance(checkpoints, int) or isinstance(checkpoints, bool):
            raise TypeError("Expected an integer for checkpoints")
        if checkpoints < 0:
            raise ValueError("checkpoints must be >= 0")
        if checkpoints > 18446744073709551615:
            raise ValueError("checkpoints must be <= 18446744073709551615")

        discrepancies = d.pop("discrepancies")
        if not isinstance(discrepancies, int) or isinstance(discrepancies, bool):
            raise TypeError("Expected an integer for discrepancies")
        if discrepancies < 0:
            raise ValueError("discrepancies must be >= 0")
        if discrepancies > 18446744073709551615:
            raise ValueError("discrepancies must be <= 18446744073709551615")

        _findings = d.pop("findings")
        if not isinstance(_findings, list):
            raise TypeError("Expected a list for findings")
        if not all(isinstance(item, str) for item in _findings):
            raise TypeError("Invalid list element for findings")
        findings = cast("list[str]", _findings)

        identity_holds = d.pop("identity_holds")
        if not isinstance(identity_holds, bool):
            raise TypeError("Expected a boolean for identity_holds")

        ok = d.pop("ok")
        if not isinstance(ok, bool):
            raise TypeError("Expected a boolean for ok")

        since = _parse_since(d.pop("since"))

        if cls is VerifyView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            verify_view = cls(
                book_verified,
                checkpoints,
                discrepancies,
                findings,
                identity_holds,
                ok,
                since,
            )
        else:
            verify_view = cls(
                book_verified=book_verified,
                checkpoints=checkpoints,
                discrepancies=discrepancies,
                findings=findings,
                identity_holds=identity_holds,
                ok=ok,
                since=since,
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
