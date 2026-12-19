from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.key_usage_view import KeyUsageView
    from ..models.member_usage_view import MemberUsageView
    from ..models.observation_usage_view import ObservationUsageView
    from ..models.usage_breakdown import UsageBreakdown
    from ..models.usage_window import UsageWindow


T = TypeVar("T", bound="UsageView")


def _parse_rate_card_version(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for rate_card_version")
    return cast("None | str", data)


def _parse_others(data: object) -> None | Unset | UsageBreakdown:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "requests" in data and "spend_micros" in data:
            others_type_0 = UsageBreakdown.from_dict(data)

            return others_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for others") from _last_err
    raise ValueError("Invalid value for others")


@_attrs_define(repr=False)
class UsageView:
    """
    Attributes:
        as_of (int): Freshness marker: the epoch this read was computed at (counters accumulate live).
        by_key (list[KeyUsageView]): Per-key aggregation (same class shape). CAPPED at the top 1000 rows by spend (the
            FinOps-relevant ordering); `by_key_truncated` says the cap fired, never a silent cut.
        by_key_truncated (bool): True when `by_key` was truncated to the cap (a deployment with more active keys than
            the
            cap). `by_member` is never capped (bounded by the configured members).
        by_member (list[MemberUsageView]): Per-(member, provider) aggregation: cost attribution by the member of the
            plane's walk
            kind that served (the FinOps unit). A row whose `member` is empty (`""`) is the plane's fee
            row (the fees kept per admission: `per_request`, `per_session`, ...), not a member.
        currency (str): The denomination of every `spend_micros` in this response (`USAGE_CURRENCY`, currently
            `"USD"`). A single-const source of truth so removal is one line. Emitted only here.
        rate_card_version (None | str): The highest history entry key used to price this read, as 40 lowercase
            hexadecimal digits.
            Supplying this key as `?as_of` selects the same inclusive history-key boundary when an earlier
            entry arrives later. Null when no row was priced through dated history.
        total (UsageBreakdown): The raw consumption counts + the derived spend estimate: the one shape shared by
            `total`,
            `by_member` rows, and `by_key` rows, so a consumer writes ONE aggregation reader.

            Every counted class is served in `classes` under the name its plane declared (D3, D4b); the
            breakdown names no class of its own.
        window (UsageWindow): A metering window: `[start, end)` epoch seconds.
        observations (list[ObservationUsageView] | Unset): Immutable observation accounting, already included in the
            totals above. Omitted when
            empty. These rows preserve the original serving subject separately from the priced one;
            a rate-card snapshot query never reprices their committed charges.
        others (None | Unset | UsageBreakdown): The summed remainder BEYOND the `by_key` cap, present exactly when
            `by_key_truncated`, so
            every unit of consumption is attributable at least to "others" (FinOps completeness:
            `total == sum(by_key) + others`).
    """

    as_of: int

    by_key: list[KeyUsageView]

    by_key_truncated: bool

    by_member: list[MemberUsageView]

    currency: str

    rate_card_version: None | str | Unset

    total: UsageBreakdown

    window: UsageWindow

    observations: list[ObservationUsageView] | Unset = UNSET

    others: None | Unset | UsageBreakdown = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.as_of, int) or isinstance(self.as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if self.as_of < 0:
            raise ValueError("as_of must be >= 0")
        if self.as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")
        as_of = self.as_of

        by_key = [by_key_item_data.to_dict() for by_key_item_data in self.by_key]

        by_key_truncated = self.by_key_truncated

        by_member = [by_member_item_data.to_dict() for by_member_item_data in self.by_member]

        currency = self.currency

        if isinstance(self.rate_card_version, Unset):
            rate_card_version = UNSET
        else:
            rate_card_version: None | str
            rate_card_version = self.rate_card_version

        total = self.total.to_dict()

        window = self.window.to_dict()

        observations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.observations, Unset):
            observations = [observations_item_data.to_dict() for observations_item_data in self.observations]

        others: dict[str, Any] | None | Unset
        if isinstance(self.others, Unset):
            others = UNSET
        elif isinstance(self.others, UsageBreakdown):
            others = self.others.to_dict()
        else:
            others = self.others

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["as_of"] = as_of
        field_dict["by_key"] = by_key
        field_dict["by_key_truncated"] = by_key_truncated
        field_dict["by_member"] = by_member
        field_dict["currency"] = currency
        field_dict["total"] = total
        field_dict["window"] = window
        if not isinstance(rate_card_version, Unset):
            field_dict["rate_card_version"] = rate_card_version
        if not isinstance(observations, Unset):
            field_dict["observations"] = observations
        if not isinstance(others, Unset):
            field_dict["others"] = others

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("UsageView.from_dict requires a mapping")
        d = dict(src_dict)
        as_of = d.pop("as_of")
        if not isinstance(as_of, int) or isinstance(as_of, bool):
            raise TypeError("Expected an integer for as_of")
        if as_of < 0:
            raise ValueError("as_of must be >= 0")
        if as_of > 18446744073709551615:
            raise ValueError("as_of must be <= 18446744073709551615")

        _by_key = d.pop("by_key")
        if not isinstance(_by_key, list):
            raise TypeError("Expected a list for by_key")
        by_key = [KeyUsageView.from_dict(by_key_item_data) for by_key_item_data in _by_key]

        by_key_truncated = d.pop("by_key_truncated")
        if not isinstance(by_key_truncated, bool):
            raise TypeError("Expected a boolean for by_key_truncated")

        _by_member = d.pop("by_member")
        if not isinstance(_by_member, list):
            raise TypeError("Expected a list for by_member")
        by_member = [MemberUsageView.from_dict(by_member_item_data) for by_member_item_data in _by_member]

        currency = d.pop("currency")
        if not isinstance(currency, str):
            raise TypeError("Expected a string for currency")

        if "rate_card_version" not in d:
            rate_card_version = UNSET
        else:
            rate_card_version = _parse_rate_card_version(d.pop("rate_card_version"))
        if isinstance(rate_card_version, str) and re.fullmatch("^[0-9a-f]{40}$", rate_card_version) is None:
            raise ValueError("Invalid value for rate_card_version")

        total = UsageBreakdown.from_dict(d.pop("total"))

        window = UsageWindow.from_dict(d.pop("window"))

        _observations = d.pop("observations", UNSET)
        observations: list[ObservationUsageView] | Unset = UNSET
        if _observations is not UNSET:
            if not isinstance(_observations, list):
                raise TypeError("Expected a list for observations")
            observations = [
                ObservationUsageView.from_dict(observations_item_data) for observations_item_data in _observations
            ]

        others = _parse_others(d.pop("others", UNSET))

        if cls is UsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            usage_view = cls(
                as_of,
                by_key,
                by_key_truncated,
                by_member,
                currency,
                rate_card_version,
                total,
                window,
                observations,
                others,
            )
        else:
            usage_view = cls(
                as_of=as_of,
                by_key=by_key,
                by_key_truncated=by_key_truncated,
                by_member=by_member,
                currency=currency,
                rate_card_version=rate_card_version,
                total=total,
                window=window,
                observations=observations,
                others=others,
            )

        if d or cls is not UsageView:
            usage_view.additional_properties = d
        return usage_view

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
from ..models.key_usage_view import KeyUsageView
from ..models.member_usage_view import MemberUsageView
from ..models.observation_usage_view import ObservationUsageView
from ..models.usage_breakdown import UsageBreakdown
from ..models.usage_window import UsageWindow
