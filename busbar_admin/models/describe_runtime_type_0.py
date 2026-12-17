from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.describe_runtime_type_0_plane_type_0 import DescribeRuntimeType0PlaneType0


T = TypeVar("T", bound="DescribeRuntimeType0")


def _parse_plane(data: object) -> DescribeRuntimeType0PlaneType0 | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if (
            isinstance(data, dict)
            and "facts" in data
            and "routes" in data
            and "data_routes" in data
            and "last_refresh" in data
        ):
            plane_type_0 = DescribeRuntimeType0PlaneType0.from_dict(data)

            return plane_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for plane") from _last_err
    raise ValueError("Invalid value for plane")


@_attrs_define(repr=False)
class DescribeRuntimeType0:
    """Closed and core-written for a plugin instance: settings, watchdog, crossings, dispatch, open, records, scrub, plane
    (each null where it does not apply); null for a core instance

        Attributes:
            crossings (Any | Unset): Core-written; null where it does not apply
            dispatch (Any | Unset): Core-written; null where it does not apply
            open_ (Any | Unset): Core-written; null where it does not apply
            plane (DescribeRuntimeType0PlaneType0 | None | Unset): A plane instance: what core holds about it; null on any
                other instance
            records (Any | Unset): Core-written; null where it does not apply
            scrub (Any | Unset): Core-written; null where it does not apply
            settings (Any | Unset): Core-written; null where it does not apply
            watchdog (Any | Unset): Core-written; null where it does not apply
    """

    crossings: Any | Unset = UNSET

    dispatch: Any | Unset = UNSET

    open_: Any | Unset = UNSET

    plane: DescribeRuntimeType0PlaneType0 | None | Unset = UNSET

    records: Any | Unset = UNSET

    scrub: Any | Unset = UNSET

    settings: Any | Unset = UNSET

    watchdog: Any | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        crossings = self.crossings

        dispatch = self.dispatch

        open_ = self.open_

        plane: dict[str, Any] | None | Unset
        if isinstance(self.plane, Unset):
            plane = UNSET
        elif isinstance(self.plane, DescribeRuntimeType0PlaneType0):
            plane = self.plane.to_dict()
        else:
            plane = self.plane

        records = self.records

        scrub = self.scrub

        settings = self.settings

        watchdog = self.watchdog

        field_dict: dict[str, Any] = dict(self.additional_properties)
        if not isinstance(crossings, Unset):
            field_dict["crossings"] = crossings
        if not isinstance(dispatch, Unset):
            field_dict["dispatch"] = dispatch
        if not isinstance(open_, Unset):
            field_dict["open"] = open_
        if not isinstance(plane, Unset):
            field_dict["plane"] = plane
        if not isinstance(records, Unset):
            field_dict["records"] = records
        if not isinstance(scrub, Unset):
            field_dict["scrub"] = scrub
        if not isinstance(settings, Unset):
            field_dict["settings"] = settings
        if not isinstance(watchdog, Unset):
            field_dict["watchdog"] = watchdog

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0.from_dict requires a mapping")
        d = dict(src_dict)
        crossings = d.pop("crossings", UNSET)

        dispatch = d.pop("dispatch", UNSET)

        open_ = d.pop("open", UNSET)

        plane = _parse_plane(d.pop("plane", UNSET))

        records = d.pop("records", UNSET)

        scrub = d.pop("scrub", UNSET)

        settings = d.pop("settings", UNSET)

        watchdog = d.pop("watchdog", UNSET)

        if cls is DescribeRuntimeType0:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0 = cls(
                crossings,
                dispatch,
                open_,
                plane,
                records,
                scrub,
                settings,
                watchdog,
            )
        else:
            describe_runtime_type_0 = cls(
                crossings=crossings,
                dispatch=dispatch,
                open_=open_,
                plane=plane,
                records=records,
                scrub=scrub,
                settings=settings,
                watchdog=watchdog,
            )

        if d or cls is not DescribeRuntimeType0:
            describe_runtime_type_0.additional_properties = d
        return describe_runtime_type_0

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
from ..models.describe_runtime_type_0_plane_type_0 import DescribeRuntimeType0PlaneType0
