from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.whoami_rate import WhoamiRate


T = TypeVar("T", bound="WhoamiRates")


@_attrs_define(repr=False)
class WhoamiRates:
    """The four budget classes, by name.

    Attributes:
        config (WhoamiRate): One admin rate budget: its limit, the window it is counted over and what is left of it.
        crud (WhoamiRate): One admin rate budget: its limit, the window it is counted over and what is left of it.
        plugin_inspect (WhoamiRate): One admin rate budget: its limit, the window it is counted over and what is left of
            it.
        read (WhoamiRate): One admin rate budget: its limit, the window it is counted over and what is left of it.
    """

    config: WhoamiRate

    crud: WhoamiRate

    plugin_inspect: WhoamiRate

    read: WhoamiRate

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        crud = self.crud.to_dict()

        plugin_inspect = self.plugin_inspect.to_dict()

        read = self.read.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config"] = config
        field_dict["crud"] = crud
        field_dict["plugin_inspect"] = plugin_inspect
        field_dict["read"] = read

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("WhoamiRates.from_dict requires a mapping")
        d = dict(src_dict)
        config = WhoamiRate.from_dict(d.pop("config"))

        crud = WhoamiRate.from_dict(d.pop("crud"))

        plugin_inspect = WhoamiRate.from_dict(d.pop("plugin_inspect"))

        read = WhoamiRate.from_dict(d.pop("read"))

        if cls is WhoamiRates:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            whoami_rates = cls(
                config,
                crud,
                plugin_inspect,
                read,
            )
        else:
            whoami_rates = cls(
                config=config,
                crud=crud,
                plugin_inspect=plugin_inspect,
                read=read,
            )

        if d or cls is not WhoamiRates:
            whoami_rates.additional_properties = d
        return whoami_rates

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
from ..models.whoami_rate import WhoamiRate
