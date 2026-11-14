from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.key_usage_view import KeyUsageView
    from ..models.model_usage_view import ModelUsageView
    from ..models.observation_usage_view import ObservationUsageView
    from ..models.usage_breakdown import UsageBreakdown
    from ..models.usage_window import UsageWindow


T = TypeVar("T", bound="UsageView")


def _parse_rate_card_version(data: object) -> None | str:
    if data is None:
        return data
    return cast("None | str", data)


def _parse_others(data: object) -> None | Unset | UsageBreakdown:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    try:
        if not isinstance(data, dict):
            raise TypeError()
        others_type_0 = UsageBreakdown.from_dict(data)

        return others_type_0
    except (TypeError, ValueError, AttributeError, KeyError):
        pass
    raise ValueError("Invalid value for others")


@_attrs_define(repr=False)
class UsageView:
    """
    Attributes:
        window (UsageWindow): A metering window: `[start, end)` epoch seconds.
        as_of (int): Freshness marker: the epoch this read was computed at (counters accumulate live).
        currency (str): The denomination of every `spend_micros` in this response (`USAGE_CURRENCY`, currently
            `"USD"`). A single-const source of truth so removal is one line. Emitted only here.
        rate_card_version (None | str): The highest history entry key used to price this read, as 40 lowercase
            hexadecimal digits.
            Supplying this key as `?as_of` selects the same inclusive history-key boundary when an earlier
            entry arrives later. Null when no row was priced through dated history.
        total (UsageBreakdown): The raw consumption counts + the derived spend estimate: the one shape shared by
            `total`,
            `by_model` rows, and `by_key` rows, so a consumer writes ONE aggregation reader.
        by_model (list[ModelUsageView]): Per-(model, provider) aggregation: cost attribution by model (the FinOps unit).
        by_key (list[KeyUsageView]): Per-key aggregation (same raw-split shape). CAPPED at the top 1000 rows by spend
            (the
            FinOps-relevant ordering); `by_key_truncated` says the cap fired, never a silent cut.
        by_key_truncated (bool): True when `by_key` was truncated to the cap (a deployment with more active keys than
            the
            cap). `by_model` is never capped (bounded by the configured model fleet).
        others (None | Unset | UsageBreakdown): The summed remainder BEYOND the `by_key` cap, present exactly when
            `by_key_truncated`, so
            every unit of consumption is attributable at least to "others" (FinOps completeness:
            `total == sum(by_key) + others`).
        observations (list[ObservationUsageView] | Unset): Immutable observation accounting, already included in the
            totals above. Omitted when
            empty. These rows preserve the original serving subject separately from the priced one;
            a rate-card snapshot query never reprices their committed charges.
    """

    window: UsageWindow
    as_of: int
    currency: str
    rate_card_version: None | str
    total: UsageBreakdown
    by_model: list[ModelUsageView]
    by_key: list[KeyUsageView]
    by_key_truncated: bool
    others: None | Unset | UsageBreakdown = UNSET
    observations: list[ObservationUsageView] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window.to_dict()

        as_of = self.as_of

        currency = self.currency

        rate_card_version: None | str
        rate_card_version = self.rate_card_version

        total = self.total.to_dict()

        by_model = []
        for by_model_item_data in self.by_model:
            by_model_item = by_model_item_data.to_dict()
            by_model.append(by_model_item)

        by_key = []
        for by_key_item_data in self.by_key:
            by_key_item = by_key_item_data.to_dict()
            by_key.append(by_key_item)

        by_key_truncated = self.by_key_truncated

        others: dict[str, Any] | None | Unset
        if isinstance(self.others, Unset):
            others = UNSET
        elif isinstance(self.others, UsageBreakdown):
            others = self.others.to_dict()
        else:
            others = self.others

        observations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.observations, Unset):
            observations = []
            for observations_item_data in self.observations:
                observations_item = observations_item_data.to_dict()
                observations.append(observations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "window": window,
                "as_of": as_of,
                "currency": currency,
                "rate_card_version": rate_card_version,
                "total": total,
                "by_model": by_model,
                "by_key": by_key,
                "by_key_truncated": by_key_truncated,
            }
        )
        if others is not UNSET:
            field_dict["others"] = others
        if observations is not UNSET:
            field_dict["observations"] = observations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        window = UsageWindow.from_dict(d.pop("window"))

        as_of = d.pop("as_of")

        currency = d.pop("currency")

        rate_card_version = _parse_rate_card_version(d.pop("rate_card_version"))

        total = UsageBreakdown.from_dict(d.pop("total"))

        by_model = []
        _by_model = d.pop("by_model")
        for by_model_item_data in _by_model:
            by_model_item = ModelUsageView.from_dict(by_model_item_data)

            by_model.append(by_model_item)

        by_key = []
        _by_key = d.pop("by_key")
        for by_key_item_data in _by_key:
            by_key_item = KeyUsageView.from_dict(by_key_item_data)

            by_key.append(by_key_item)

        by_key_truncated = d.pop("by_key_truncated")

        others = _parse_others(d.pop("others", UNSET))

        _observations = d.pop("observations", UNSET)
        observations: list[ObservationUsageView] | Unset = UNSET
        if _observations is not UNSET:
            observations = []
            for observations_item_data in _observations:
                observations_item = ObservationUsageView.from_dict(observations_item_data)

                observations.append(observations_item)

        if cls is UsageView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            usage_view = cls(
                window,
                as_of,
                currency,
                rate_card_version,
                total,
                by_model,
                by_key,
                by_key_truncated,
                others,
                observations,
            )
        else:
            usage_view = cls(
                window=window,
                as_of=as_of,
                currency=currency,
                rate_card_version=rate_card_version,
                total=total,
                by_model=by_model,
                by_key=by_key,
                by_key_truncated=by_key_truncated,
                others=others,
                observations=observations,
            )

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
from ..models.model_usage_view import ModelUsageView
from ..models.observation_usage_view import ObservationUsageView
from ..models.usage_breakdown import UsageBreakdown
from ..models.usage_window import UsageWindow
