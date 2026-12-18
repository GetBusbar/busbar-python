from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.key_usage_view_classes import KeyUsageViewClasses


T = TypeVar("T", bound="KeyUsageView")


def _parse_name(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for name")
    return cast("None | str", data)


@_attrs_define(repr=False)
class KeyUsageView:
    """One key's row of the per-key aggregation: the key id/name (never the secret) + its counts.

    Attributes:
        id (str):
        name (None | str): The key's display name; `None` when the key was deleted after metering accumulated (history
            outlives the key; the id still attributes it).
        requests (int):
        spend_micros (int): Busbar's derived cost estimate in MICRO-units of the ABSTRACT cost unit (1e-6 unit -
            integer math, sub-cent precise, no float drift), recomputed at read time from the counts x
            the dated rate-card history (each row priced at the rate card in force at its own instant, plus
            the flat per-request fee). A JSON integer, truncated toward zero from the exact sum of the
            rows this object covers (so the figures of `total`, `by_member[]` and `by_key[]` are each
            truncated apart). Busbar attaches no currency - the rate card's numbers are whatever unit
            the operator priced in; display/denomination is entirely the consumer's concern. A consumer
            with its own price catalog recomputes from the raw class counts instead.
        classes (KeyUsageViewClasses | Unset): Every ledgered raw class, keyed by the class name the plane declared
            ([`ClassUsage`]), with
            its count and its cost. Classes are disjoint; a plane's declared parent totals are not
            repeated here. Absent when the row carries none.
    """

    id: str

    name: None | str

    requests: int

    spend_micros: int

    classes: KeyUsageViewClasses | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")
        if not isinstance(self.spend_micros, int) or isinstance(self.spend_micros, bool):
            raise TypeError("Expected an integer for spend_micros")
        if self.spend_micros < -9223372036854775808:
            raise ValueError("spend_micros must be >= -9223372036854775808")
        if self.spend_micros > 9223372036854775807:
            raise ValueError("spend_micros must be <= 9223372036854775807")

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        if not isinstance(self.requests, int) or isinstance(self.requests, bool):
            raise TypeError("Expected an integer for requests")
        if self.requests < 0:
            raise ValueError("requests must be >= 0")
        if self.requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")
        requests = self.requests

        if not isinstance(self.spend_micros, int) or isinstance(self.spend_micros, bool):
            raise TypeError("Expected an integer for spend_micros")
        if self.spend_micros < -9223372036854775808:
            raise ValueError("spend_micros must be >= -9223372036854775808")
        if self.spend_micros > 9223372036854775807:
            raise ValueError("spend_micros must be <= 9223372036854775807")
        spend_micros = self.spend_micros

        classes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.classes, Unset):
            classes = self.classes.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["id"] = id
        field_dict["name"] = name
        field_dict["requests"] = requests
        field_dict["spend_micros"] = spend_micros
        if not isinstance(classes, Unset):
            field_dict["classes"] = classes

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("KeyUsageView.from_dict requires a mapping")
        d = dict(src_dict)
        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        name = _parse_name(d.pop("name"))

        requests = d.pop("requests")
        if not isinstance(requests, int) or isinstance(requests, bool):
            raise TypeError("Expected an integer for requests")
        if requests < 0:
            raise ValueError("requests must be >= 0")
        if requests > 18446744073709551615:
            raise ValueError("requests must be <= 18446744073709551615")

        spend_micros = d.pop("spend_micros")
        if not isinstance(spend_micros, int) or isinstance(spend_micros, bool):
            raise TypeError("Expected an integer for spend_micros")
        if spend_micros < -9223372036854775808:
            raise ValueError("spend_micros must be >= -9223372036854775808")
        if spend_micros > 9223372036854775807:
            raise ValueError("spend_micros must be <= 9223372036854775807")

        _classes = d.pop("classes", UNSET)
        classes: KeyUsageViewClasses | Unset
        if isinstance(_classes, Unset):
            classes = UNSET
        else:
            classes = KeyUsageViewClasses.from_dict(_classes)

        if cls is KeyUsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            key_usage_view = cls(
                id,
                name,
                requests,
                spend_micros,
                classes,
            )
        else:
            key_usage_view = cls(
                id=id,
                name=name,
                requests=requests,
                spend_micros=spend_micros,
                classes=classes,
            )

        if d or cls is not KeyUsageView:
            key_usage_view.additional_properties = d
        return key_usage_view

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
from ..models.key_usage_view_classes import KeyUsageViewClasses
