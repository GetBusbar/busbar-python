from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_tree_view_digest import ConfigTreeViewDigest
    from ..models.config_tree_view_layers import ConfigTreeViewLayers
    from ..models.config_tree_view_sections import ConfigTreeViewSections


T = TypeVar("T", bound="ConfigTreeView")


@_attrs_define(repr=False)
class ConfigTreeView:
    """
    Attributes:
        config_generation (int):
        config_version (int):
        layer (str):
        view (str):
        digest (ConfigTreeViewDigest | Unset): AR-20: sha256 over the projected document and each projected section
        layers (ConfigTreeViewLayers | Unset): declared: `base` and/or `overlay`, each {state, source, digest, sections}
            (`overlay` adds `version`), or {state, reason} when not served
        meaning (str | Unset):
        reload_to_apply (list[str] | Unset):
        sections (ConfigTreeViewSections | Unset): effective: section name to its projected value; `process.inputs`
            lists the command-line and environment inputs ({name, source, set, shown, value})
        state (str | Unset): effective: `configured`, `restart_pending` or `unavailable`
        unavailable_from_resolved (list[str] | Unset):
    """

    config_generation: int

    config_version: int

    layer: str

    view: str

    digest: ConfigTreeViewDigest | Unset = UNSET

    layers: ConfigTreeViewLayers | Unset = UNSET

    meaning: str | Unset = UNSET

    reload_to_apply: list[str] | Unset = UNSET

    sections: ConfigTreeViewSections | Unset = UNSET

    state: str | Unset = UNSET

    unavailable_from_resolved: list[str] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.config_generation, int) or isinstance(self.config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if self.config_generation < 0:
            raise ValueError("config_generation must be >= 0")
        config_generation = self.config_generation

        if not isinstance(self.config_version, int) or isinstance(self.config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if self.config_version < 0:
            raise ValueError("config_version must be >= 0")
        config_version = self.config_version

        layer = self.layer

        view = self.view

        digest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.digest, Unset):
            digest = self.digest.to_dict()

        layers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.layers, Unset):
            layers = self.layers.to_dict()

        meaning = self.meaning

        reload_to_apply: list[str] | Unset = UNSET
        if not isinstance(self.reload_to_apply, Unset):
            reload_to_apply = self.reload_to_apply

        sections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = self.sections.to_dict()

        state = self.state

        unavailable_from_resolved: list[str] | Unset = UNSET
        if not isinstance(self.unavailable_from_resolved, Unset):
            unavailable_from_resolved = self.unavailable_from_resolved

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["config_generation"] = config_generation
        field_dict["config_version"] = config_version
        field_dict["layer"] = layer
        field_dict["view"] = view
        if not isinstance(digest, Unset):
            field_dict["digest"] = digest
        if not isinstance(layers, Unset):
            field_dict["layers"] = layers
        if not isinstance(meaning, Unset):
            field_dict["meaning"] = meaning
        if not isinstance(reload_to_apply, Unset):
            field_dict["reload_to_apply"] = reload_to_apply
        if not isinstance(sections, Unset):
            field_dict["sections"] = sections
        if not isinstance(state, Unset):
            field_dict["state"] = state
        if not isinstance(unavailable_from_resolved, Unset):
            field_dict["unavailable_from_resolved"] = unavailable_from_resolved

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("ConfigTreeView.from_dict requires a mapping")
        d = dict(src_dict)
        config_generation = d.pop("config_generation")
        if not isinstance(config_generation, int) or isinstance(config_generation, bool):
            raise TypeError("Expected an integer for config_generation")
        if config_generation < 0:
            raise ValueError("config_generation must be >= 0")

        config_version = d.pop("config_version")
        if not isinstance(config_version, int) or isinstance(config_version, bool):
            raise TypeError("Expected an integer for config_version")
        if config_version < 0:
            raise ValueError("config_version must be >= 0")

        layer = d.pop("layer")
        if not isinstance(layer, str):
            raise TypeError("Expected a string for layer")

        view = d.pop("view")
        if not isinstance(view, str):
            raise TypeError("Expected a string for view")

        _digest = d.pop("digest", UNSET)
        digest: ConfigTreeViewDigest | Unset
        if isinstance(_digest, Unset):
            digest = UNSET
        else:
            digest = ConfigTreeViewDigest.from_dict(_digest)

        _layers = d.pop("layers", UNSET)
        layers: ConfigTreeViewLayers | Unset
        if isinstance(_layers, Unset):
            layers = UNSET
        else:
            layers = ConfigTreeViewLayers.from_dict(_layers)

        meaning = d.pop("meaning", UNSET)
        if not isinstance(meaning, Unset) and (not isinstance(meaning, str)):
            raise TypeError("Expected a string for meaning")

        _reload_to_apply = d.pop("reload_to_apply", UNSET)
        reload_to_apply: list[str] | Unset = UNSET
        if _reload_to_apply is not UNSET:
            if not isinstance(_reload_to_apply, list):
                raise TypeError("Expected a list for reload_to_apply")
            if not all(isinstance(item, str) for item in _reload_to_apply):
                raise TypeError("Invalid list element for reload_to_apply")
            reload_to_apply = cast("list[str]", _reload_to_apply)

        _sections = d.pop("sections", UNSET)
        sections: ConfigTreeViewSections | Unset
        if isinstance(_sections, Unset):
            sections = UNSET
        else:
            sections = ConfigTreeViewSections.from_dict(_sections)

        state = d.pop("state", UNSET)
        if not isinstance(state, Unset) and (not isinstance(state, str)):
            raise TypeError("Expected a string for state")

        _unavailable_from_resolved = d.pop("unavailable_from_resolved", UNSET)
        unavailable_from_resolved: list[str] | Unset = UNSET
        if _unavailable_from_resolved is not UNSET:
            if not isinstance(_unavailable_from_resolved, list):
                raise TypeError("Expected a list for unavailable_from_resolved")
            if not all(isinstance(item, str) for item in _unavailable_from_resolved):
                raise TypeError("Invalid list element for unavailable_from_resolved")
            unavailable_from_resolved = cast("list[str]", _unavailable_from_resolved)

        if cls is ConfigTreeView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            config_tree_view = cls(
                config_generation,
                config_version,
                layer,
                view,
                digest,
                layers,
                meaning,
                reload_to_apply,
                sections,
                state,
                unavailable_from_resolved,
            )
        else:
            config_tree_view = cls(
                config_generation=config_generation,
                config_version=config_version,
                layer=layer,
                view=view,
                digest=digest,
                layers=layers,
                meaning=meaning,
                reload_to_apply=reload_to_apply,
                sections=sections,
                state=state,
                unavailable_from_resolved=unavailable_from_resolved,
            )

        if d or cls is not ConfigTreeView:
            config_tree_view.additional_properties = d
        return config_tree_view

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
from ..models.config_tree_view_digest import ConfigTreeViewDigest
from ..models.config_tree_view_layers import ConfigTreeViewLayers
from ..models.config_tree_view_sections import ConfigTreeViewSections
