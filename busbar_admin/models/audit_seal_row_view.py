from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.audit_break_view import AuditBreakView
    from ..models.audit_stamp_view import AuditStampView


T = TypeVar("T", bound="AuditSealRowView")


def _parse_break_(data: object) -> AuditBreakView | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "kind" in data
            and "node" in data
            and "sealer" in data
            and "last_good" in data
            and "unsealed_from" in data
            and "unsealed_to" in data
            and "journal_from" in data
            and "journal_to" in data
            and "reason" in data
            and "detected_ms" in data
            and "host" in data
            and "crypto" in data
            and "sig_alg" in data
            and "key_id" in data
            and "signature" in data
        ):
            break_type_0 = AuditBreakView.from_dict(data)

            return break_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for break_") from _last_err
    raise ValueError("Invalid value for break_")


def _parse_sealer(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for sealer")
    return cast("int | None | Unset", data)


def _parse_stamp(data: object) -> AuditStampView | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "node" in data
            and "from" in data
            and "to" in data
            and "fingerprint" in data
            and "kind" in data
            and "sealer" in data
            and "host" in data
            and "every" in data
            and "stamped_ms" in data
            and "down_from_ms" in data
            and "down_to_ms" in data
            and "crypto" in data
            and "sig_alg" in data
            and "key_id" in data
            and "key_cert" in data
            and "signature" in data
        ):
            stamp_type_0 = AuditStampView.from_dict(data)

            return stamp_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for stamp") from _last_err
    raise ValueError("Invalid value for stamp")


def _parse_through(data: object) -> int | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, int) and not isinstance(data, bool)):
        raise TypeError("Invalid value for through")
    return cast("int | None | Unset", data)


@_attrs_define(repr=False)
class AuditSealRowView:
    """A node's seal row: who sealed it and how (`clean`, `stamp`, `break`, or `undecodable`).

    Attributes:
        outcome (str):
        break_ (AuditBreakView | None | Unset): `break` only: the signed break notice.
        sealer (int | None | Unset): The successor node that wrote it; absent when the row does not decode.
        stamp (AuditStampView | None | Unset): `stamp` only: the signed `after_restart` page.
        through (int | None | Unset): `clean` only: the node's tail line.
    """

    outcome: str

    break_: AuditBreakView | None | Unset = UNSET

    sealer: int | None | Unset = UNSET

    stamp: AuditStampView | None | Unset = UNSET

    through: int | None | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.sealer, Unset) and self.sealer is not None:
            if not isinstance(self.sealer, int) or isinstance(self.sealer, bool):
                raise TypeError("Expected an integer for sealer")
            if self.sealer < 0:
                raise ValueError("sealer must be >= 0")
            if self.sealer > 18446744073709551615:
                raise ValueError("sealer must be <= 18446744073709551615")
        if not isinstance(self.through, Unset) and self.through is not None:
            if not isinstance(self.through, int) or isinstance(self.through, bool):
                raise TypeError("Expected an integer for through")
            if self.through < 0:
                raise ValueError("through must be >= 0")
            if self.through > 18446744073709551615:
                raise ValueError("through must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome

        break_: dict[str, Any] | None | Unset
        if isinstance(self.break_, Unset):
            break_ = UNSET
        elif isinstance(self.break_, AuditBreakView):
            break_ = self.break_.to_dict()
        else:
            break_ = self.break_

        if not isinstance(self.sealer, Unset) and self.sealer is not None:
            if not isinstance(self.sealer, int) or isinstance(self.sealer, bool):
                raise TypeError("Expected an integer for sealer")
            if self.sealer < 0:
                raise ValueError("sealer must be >= 0")
            if self.sealer > 18446744073709551615:
                raise ValueError("sealer must be <= 18446744073709551615")
        sealer: int | None | Unset
        if isinstance(self.sealer, Unset):
            sealer = UNSET
        else:
            sealer = self.sealer

        stamp: dict[str, Any] | None | Unset
        if isinstance(self.stamp, Unset):
            stamp = UNSET
        elif isinstance(self.stamp, AuditStampView):
            stamp = self.stamp.to_dict()
        else:
            stamp = self.stamp

        if not isinstance(self.through, Unset) and self.through is not None:
            if not isinstance(self.through, int) or isinstance(self.through, bool):
                raise TypeError("Expected an integer for through")
            if self.through < 0:
                raise ValueError("through must be >= 0")
            if self.through > 18446744073709551615:
                raise ValueError("through must be <= 18446744073709551615")
        through: int | None | Unset
        if isinstance(self.through, Unset):
            through = UNSET
        else:
            through = self.through

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["outcome"] = outcome
        if not isinstance(break_, Unset):
            field_dict["break"] = break_
        if not isinstance(sealer, Unset):
            field_dict["sealer"] = sealer
        if not isinstance(stamp, Unset):
            field_dict["stamp"] = stamp
        if not isinstance(through, Unset):
            field_dict["through"] = through

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("AuditSealRowView.from_dict requires a mapping")
        d = dict(src_dict)
        outcome = d.pop("outcome")
        if not isinstance(outcome, str):
            raise TypeError("Expected a string for outcome")

        break_ = _parse_break_(d.pop("break", UNSET))

        sealer = _parse_sealer(d.pop("sealer", UNSET))

        if not isinstance(sealer, Unset) and sealer is not None:
            if not isinstance(sealer, int) or isinstance(sealer, bool):
                raise TypeError("Expected an integer for sealer")
            if sealer < 0:
                raise ValueError("sealer must be >= 0")
            if sealer > 18446744073709551615:
                raise ValueError("sealer must be <= 18446744073709551615")

        stamp = _parse_stamp(d.pop("stamp", UNSET))

        through = _parse_through(d.pop("through", UNSET))

        if not isinstance(through, Unset) and through is not None:
            if not isinstance(through, int) or isinstance(through, bool):
                raise TypeError("Expected an integer for through")
            if through < 0:
                raise ValueError("through must be >= 0")
            if through > 18446744073709551615:
                raise ValueError("through must be <= 18446744073709551615")

        if cls is AuditSealRowView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            audit_seal_row_view = cls(
                outcome,
                break_,
                sealer,
                stamp,
                through,
            )
        else:
            audit_seal_row_view = cls(
                outcome=outcome,
                break_=break_,
                sealer=sealer,
                stamp=stamp,
                through=through,
            )

        if d or cls is not AuditSealRowView:
            audit_seal_row_view.additional_properties = d
        return audit_seal_row_view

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
from ..models.audit_break_view import AuditBreakView
from ..models.audit_stamp_view import AuditStampView
