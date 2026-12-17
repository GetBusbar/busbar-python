from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.describe_runtime_type_0_plane_type_0_facts_billable_classes_item import (
        DescribeRuntimeType0PlaneType0FactsBillableClassesItem,
    )
    from ..models.describe_runtime_type_0_plane_type_0_facts_metric_families_item import (
        DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem,
    )
    from ..models.describe_runtime_type_0_plane_type_0_facts_served_op_classes_item import (
        DescribeRuntimeType0PlaneType0FactsServedOpClassesItem,
    )
    from ..models.describe_runtime_type_0_plane_type_0_facts_unit_sums_item import (
        DescribeRuntimeType0PlaneType0FactsUnitSumsItem,
    )


T = TypeVar("T", bound="DescribeRuntimeType0PlaneType0Facts")


@_attrs_define(repr=False)
class DescribeRuntimeType0PlaneType0Facts:
    """The plane's declaration

    Attributes:
        admin_noun (str | Unset):
        audit_kind (str | Unset):
        billable_classes (list[DescribeRuntimeType0PlaneType0FactsBillableClassesItem] | Unset):
        config_section (str | Unset): The configuration section it declares
        fallback (bool | Unset): Whether the unqualified 1.5.5 lanes are its
        fee_units (list[str] | Unset):
        metric_families (list[DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem] | Unset):
        owned_config_sections (list[str] | Unset):
        plane (str | Unset): Its registry key
        record_kinds (list[str] | Unset):
        root_term (str | Unset): Its one root config term (the section it declares)
        scope_kinds (list[str] | Unset): The kinds its grant (`allowed_<root term>`) reaches
        served_op_classes (list[DescribeRuntimeType0PlaneType0FactsServedOpClassesItem] | Unset):
        signing (bool | Unset): Whether it signs with a domain of its own
        subject_noun (str | Unset):
        unit_sums (list[DescribeRuntimeType0PlaneType0FactsUnitSumsItem] | Unset): The sums it declared over its own
            classes, in declared order: each a unit named by `name`, counting its member `classes` together
        units (list[str] | Unset): Every name a rate card, a limit and a budget accept for it: its classes that are not
            fee units, then its sums
    """

    admin_noun: str | Unset = UNSET

    audit_kind: str | Unset = UNSET

    billable_classes: list[DescribeRuntimeType0PlaneType0FactsBillableClassesItem] | Unset = UNSET

    config_section: str | Unset = UNSET

    fallback: bool | Unset = UNSET

    fee_units: list[str] | Unset = UNSET

    metric_families: list[DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem] | Unset = UNSET

    owned_config_sections: list[str] | Unset = UNSET

    plane: str | Unset = UNSET

    record_kinds: list[str] | Unset = UNSET

    root_term: str | Unset = UNSET

    scope_kinds: list[str] | Unset = UNSET

    served_op_classes: list[DescribeRuntimeType0PlaneType0FactsServedOpClassesItem] | Unset = UNSET

    signing: bool | Unset = UNSET

    subject_noun: str | Unset = UNSET

    unit_sums: list[DescribeRuntimeType0PlaneType0FactsUnitSumsItem] | Unset = UNSET

    units: list[str] | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        admin_noun = self.admin_noun

        audit_kind = self.audit_kind

        billable_classes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.billable_classes, Unset):
            billable_classes = [
                billable_classes_item_data.to_dict() for billable_classes_item_data in self.billable_classes
            ]

        config_section = self.config_section

        fallback = self.fallback

        fee_units: list[str] | Unset = UNSET
        if not isinstance(self.fee_units, Unset):
            fee_units = self.fee_units

        metric_families: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.metric_families, Unset):
            metric_families = [
                metric_families_item_data.to_dict() for metric_families_item_data in self.metric_families
            ]

        owned_config_sections: list[str] | Unset = UNSET
        if not isinstance(self.owned_config_sections, Unset):
            owned_config_sections = self.owned_config_sections

        plane = self.plane

        record_kinds: list[str] | Unset = UNSET
        if not isinstance(self.record_kinds, Unset):
            record_kinds = self.record_kinds

        root_term = self.root_term

        scope_kinds: list[str] | Unset = UNSET
        if not isinstance(self.scope_kinds, Unset):
            scope_kinds = self.scope_kinds

        served_op_classes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.served_op_classes, Unset):
            served_op_classes = [
                served_op_classes_item_data.to_dict() for served_op_classes_item_data in self.served_op_classes
            ]

        signing = self.signing

        subject_noun = self.subject_noun

        unit_sums: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unit_sums, Unset):
            unit_sums = [unit_sums_item_data.to_dict() for unit_sums_item_data in self.unit_sums]

        units: list[str] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = self.units

        field_dict: dict[str, Any] = dict(self.additional_properties)
        if not isinstance(admin_noun, Unset):
            field_dict["admin_noun"] = admin_noun
        if not isinstance(audit_kind, Unset):
            field_dict["audit_kind"] = audit_kind
        if not isinstance(billable_classes, Unset):
            field_dict["billable_classes"] = billable_classes
        if not isinstance(config_section, Unset):
            field_dict["config_section"] = config_section
        if not isinstance(fallback, Unset):
            field_dict["fallback"] = fallback
        if not isinstance(fee_units, Unset):
            field_dict["fee_units"] = fee_units
        if not isinstance(metric_families, Unset):
            field_dict["metric_families"] = metric_families
        if not isinstance(owned_config_sections, Unset):
            field_dict["owned_config_sections"] = owned_config_sections
        if not isinstance(plane, Unset):
            field_dict["plane"] = plane
        if not isinstance(record_kinds, Unset):
            field_dict["record_kinds"] = record_kinds
        if not isinstance(root_term, Unset):
            field_dict["root_term"] = root_term
        if not isinstance(scope_kinds, Unset):
            field_dict["scope_kinds"] = scope_kinds
        if not isinstance(served_op_classes, Unset):
            field_dict["served_op_classes"] = served_op_classes
        if not isinstance(signing, Unset):
            field_dict["signing"] = signing
        if not isinstance(subject_noun, Unset):
            field_dict["subject_noun"] = subject_noun
        if not isinstance(unit_sums, Unset):
            field_dict["unit_sums"] = unit_sums
        if not isinstance(units, Unset):
            field_dict["units"] = units

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeRuntimeType0PlaneType0Facts.from_dict requires a mapping")
        d = dict(src_dict)
        admin_noun = d.pop("admin_noun", UNSET)
        if not isinstance(admin_noun, Unset) and (not isinstance(admin_noun, str)):
            raise TypeError("Expected a string for admin_noun")

        audit_kind = d.pop("audit_kind", UNSET)
        if not isinstance(audit_kind, Unset) and (not isinstance(audit_kind, str)):
            raise TypeError("Expected a string for audit_kind")

        _billable_classes = d.pop("billable_classes", UNSET)
        billable_classes: list[DescribeRuntimeType0PlaneType0FactsBillableClassesItem] | Unset = UNSET
        if _billable_classes is not UNSET:
            if not isinstance(_billable_classes, list):
                raise TypeError("Expected a list for billable_classes")
            billable_classes = [
                DescribeRuntimeType0PlaneType0FactsBillableClassesItem.from_dict(billable_classes_item_data)
                for billable_classes_item_data in _billable_classes
            ]

        config_section = d.pop("config_section", UNSET)
        if not isinstance(config_section, Unset) and (not isinstance(config_section, str)):
            raise TypeError("Expected a string for config_section")

        fallback = d.pop("fallback", UNSET)
        if not isinstance(fallback, Unset) and (not isinstance(fallback, bool)):
            raise TypeError("Expected a boolean for fallback")

        _fee_units = d.pop("fee_units", UNSET)
        fee_units: list[str] | Unset = UNSET
        if _fee_units is not UNSET:
            if not isinstance(_fee_units, list):
                raise TypeError("Expected a list for fee_units")
            if not all(isinstance(item, str) for item in _fee_units):
                raise TypeError("Invalid list element for fee_units")
            fee_units = cast("list[str]", _fee_units)

        _metric_families = d.pop("metric_families", UNSET)
        metric_families: list[DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem] | Unset = UNSET
        if _metric_families is not UNSET:
            if not isinstance(_metric_families, list):
                raise TypeError("Expected a list for metric_families")
            metric_families = [
                DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem.from_dict(metric_families_item_data)
                for metric_families_item_data in _metric_families
            ]

        _owned_config_sections = d.pop("owned_config_sections", UNSET)
        owned_config_sections: list[str] | Unset = UNSET
        if _owned_config_sections is not UNSET:
            if not isinstance(_owned_config_sections, list):
                raise TypeError("Expected a list for owned_config_sections")
            if not all(isinstance(item, str) for item in _owned_config_sections):
                raise TypeError("Invalid list element for owned_config_sections")
            owned_config_sections = cast("list[str]", _owned_config_sections)

        plane = d.pop("plane", UNSET)
        if not isinstance(plane, Unset) and (not isinstance(plane, str)):
            raise TypeError("Expected a string for plane")

        _record_kinds = d.pop("record_kinds", UNSET)
        record_kinds: list[str] | Unset = UNSET
        if _record_kinds is not UNSET:
            if not isinstance(_record_kinds, list):
                raise TypeError("Expected a list for record_kinds")
            if not all(isinstance(item, str) for item in _record_kinds):
                raise TypeError("Invalid list element for record_kinds")
            record_kinds = cast("list[str]", _record_kinds)

        root_term = d.pop("root_term", UNSET)
        if not isinstance(root_term, Unset) and (not isinstance(root_term, str)):
            raise TypeError("Expected a string for root_term")

        _scope_kinds = d.pop("scope_kinds", UNSET)
        scope_kinds: list[str] | Unset = UNSET
        if _scope_kinds is not UNSET:
            if not isinstance(_scope_kinds, list):
                raise TypeError("Expected a list for scope_kinds")
            if not all(isinstance(item, str) for item in _scope_kinds):
                raise TypeError("Invalid list element for scope_kinds")
            scope_kinds = cast("list[str]", _scope_kinds)

        _served_op_classes = d.pop("served_op_classes", UNSET)
        served_op_classes: list[DescribeRuntimeType0PlaneType0FactsServedOpClassesItem] | Unset = UNSET
        if _served_op_classes is not UNSET:
            if not isinstance(_served_op_classes, list):
                raise TypeError("Expected a list for served_op_classes")
            served_op_classes = [
                DescribeRuntimeType0PlaneType0FactsServedOpClassesItem.from_dict(served_op_classes_item_data)
                for served_op_classes_item_data in _served_op_classes
            ]

        signing = d.pop("signing", UNSET)
        if not isinstance(signing, Unset) and (not isinstance(signing, bool)):
            raise TypeError("Expected a boolean for signing")

        subject_noun = d.pop("subject_noun", UNSET)
        if not isinstance(subject_noun, Unset) and (not isinstance(subject_noun, str)):
            raise TypeError("Expected a string for subject_noun")

        _unit_sums = d.pop("unit_sums", UNSET)
        unit_sums: list[DescribeRuntimeType0PlaneType0FactsUnitSumsItem] | Unset = UNSET
        if _unit_sums is not UNSET:
            if not isinstance(_unit_sums, list):
                raise TypeError("Expected a list for unit_sums")
            unit_sums = [
                DescribeRuntimeType0PlaneType0FactsUnitSumsItem.from_dict(unit_sums_item_data)
                for unit_sums_item_data in _unit_sums
            ]

        _units = d.pop("units", UNSET)
        units: list[str] | Unset = UNSET
        if _units is not UNSET:
            if not isinstance(_units, list):
                raise TypeError("Expected a list for units")
            if not all(isinstance(item, str) for item in _units):
                raise TypeError("Invalid list element for units")
            units = cast("list[str]", _units)

        if cls is DescribeRuntimeType0PlaneType0Facts:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_runtime_type_0_plane_type_0_facts = cls(
                admin_noun,
                audit_kind,
                billable_classes,
                config_section,
                fallback,
                fee_units,
                metric_families,
                owned_config_sections,
                plane,
                record_kinds,
                root_term,
                scope_kinds,
                served_op_classes,
                signing,
                subject_noun,
                unit_sums,
                units,
            )
        else:
            describe_runtime_type_0_plane_type_0_facts = cls(
                admin_noun=admin_noun,
                audit_kind=audit_kind,
                billable_classes=billable_classes,
                config_section=config_section,
                fallback=fallback,
                fee_units=fee_units,
                metric_families=metric_families,
                owned_config_sections=owned_config_sections,
                plane=plane,
                record_kinds=record_kinds,
                root_term=root_term,
                scope_kinds=scope_kinds,
                served_op_classes=served_op_classes,
                signing=signing,
                subject_noun=subject_noun,
                unit_sums=unit_sums,
                units=units,
            )

        if d or cls is not DescribeRuntimeType0PlaneType0Facts:
            describe_runtime_type_0_plane_type_0_facts.additional_properties = d
        return describe_runtime_type_0_plane_type_0_facts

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
from ..models.describe_runtime_type_0_plane_type_0_facts_billable_classes_item import (
    DescribeRuntimeType0PlaneType0FactsBillableClassesItem,
)
from ..models.describe_runtime_type_0_plane_type_0_facts_metric_families_item import (
    DescribeRuntimeType0PlaneType0FactsMetricFamiliesItem,
)
from ..models.describe_runtime_type_0_plane_type_0_facts_served_op_classes_item import (
    DescribeRuntimeType0PlaneType0FactsServedOpClassesItem,
)
from ..models.describe_runtime_type_0_plane_type_0_facts_unit_sums_item import (
    DescribeRuntimeType0PlaneType0FactsUnitSumsItem,
)
