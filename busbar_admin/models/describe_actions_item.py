from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.describe_actions_item_input_schema import DescribeActionsItemInputSchema
    from ..models.describe_actions_item_source import DescribeActionsItemSource


T = TypeVar("T", bound="DescribeActionsItem")


@_attrs_define(repr=False)
class DescribeActionsItem:
    """
    Attributes:
        effect (Literal['mutation']):
        etag (str):
        href (Literal['/api/v1/admin/config/settings']):
        id (Literal['settings']):
        input_schema (DescribeActionsItemInputSchema):
        method (Literal['PUT']):
        operation_id (Literal['PutConfigSettings']):
        output_schema_ref (Literal['#/components/schemas/ConfigDocumentMutationView']):
        request_mode (Literal['instance_edit']):
        required_scope (Literal['full']):
        semantics (Literal['explicit_top_level_set_remove']):
        source (DescribeActionsItemSource):
        target_revision (str):
        verb (Literal['put_config_settings']):
    """

    effect: Literal["mutation"]

    etag: str

    href: Literal["/api/v1/admin/config/settings"]

    id: Literal["settings"]

    input_schema: DescribeActionsItemInputSchema

    method: Literal["PUT"]

    operation_id: Literal["PutConfigSettings"]

    output_schema_ref: Literal["#/components/schemas/ConfigDocumentMutationView"]

    request_mode: Literal["instance_edit"]

    required_scope: Literal["full"]

    semantics: Literal["explicit_top_level_set_remove"]

    source: DescribeActionsItemSource

    target_revision: str

    verb: Literal["put_config_settings"]

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        effect = self.effect

        etag = self.etag

        href = self.href

        id = self.id

        input_schema = self.input_schema.to_dict()

        method = self.method

        operation_id = self.operation_id

        output_schema_ref = self.output_schema_ref

        request_mode = self.request_mode

        required_scope = self.required_scope

        semantics = self.semantics

        source = self.source.to_dict()

        target_revision = self.target_revision

        verb = self.verb

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["effect"] = effect
        field_dict["etag"] = etag
        field_dict["href"] = href
        field_dict["id"] = id
        field_dict["input_schema"] = input_schema
        field_dict["method"] = method
        field_dict["operation_id"] = operation_id
        field_dict["output_schema_ref"] = output_schema_ref
        field_dict["request_mode"] = request_mode
        field_dict["required_scope"] = required_scope
        field_dict["semantics"] = semantics
        field_dict["source"] = source
        field_dict["target_revision"] = target_revision
        field_dict["verb"] = verb

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("DescribeActionsItem.from_dict requires a mapping")
        d = dict(src_dict)
        effect = cast("Literal['mutation']", d.pop("effect"))
        if effect != "mutation":
            raise ValueError("effect must match const 'mutation'")

        etag = d.pop("etag")
        if not isinstance(etag, str):
            raise TypeError("Expected a string for etag")

        href = cast("Literal['/api/v1/admin/config/settings']", d.pop("href"))
        if href != "/api/v1/admin/config/settings":
            raise ValueError("href must match const '/api/v1/admin/config/settings'")

        id = cast("Literal['settings']", d.pop("id"))
        if id != "settings":
            raise ValueError("id must match const 'settings'")

        input_schema = DescribeActionsItemInputSchema.from_dict(d.pop("input_schema"))

        method = cast("Literal['PUT']", d.pop("method"))
        if method != "PUT":
            raise ValueError("method must match const 'PUT'")

        operation_id = cast("Literal['PutConfigSettings']", d.pop("operation_id"))
        if operation_id != "PutConfigSettings":
            raise ValueError("operation_id must match const 'PutConfigSettings'")

        output_schema_ref = cast(
            "Literal['#/components/schemas/ConfigDocumentMutationView']", d.pop("output_schema_ref")
        )
        if output_schema_ref != "#/components/schemas/ConfigDocumentMutationView":
            raise ValueError("output_schema_ref must match const '#/components/schemas/ConfigDocumentMutationView'")

        request_mode = cast("Literal['instance_edit']", d.pop("request_mode"))
        if request_mode != "instance_edit":
            raise ValueError("request_mode must match const 'instance_edit'")

        required_scope = cast("Literal['full']", d.pop("required_scope"))
        if required_scope != "full":
            raise ValueError("required_scope must match const 'full'")

        semantics = cast("Literal['explicit_top_level_set_remove']", d.pop("semantics"))
        if semantics != "explicit_top_level_set_remove":
            raise ValueError("semantics must match const 'explicit_top_level_set_remove'")

        source = DescribeActionsItemSource.from_dict(d.pop("source"))

        target_revision = d.pop("target_revision")
        if not isinstance(target_revision, str):
            raise TypeError("Expected a string for target_revision")
        if re.fullmatch("^[0-9a-f]{64}$", target_revision) is None:
            raise ValueError("Invalid value for target_revision")

        verb = cast("Literal['put_config_settings']", d.pop("verb"))
        if verb != "put_config_settings":
            raise ValueError("verb must match const 'put_config_settings'")

        if cls is DescribeActionsItem:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe_actions_item = cls(
                effect,
                etag,
                href,
                id,
                input_schema,
                method,
                operation_id,
                output_schema_ref,
                request_mode,
                required_scope,
                semantics,
                source,
                target_revision,
                verb,
            )
        else:
            describe_actions_item = cls(
                effect=effect,
                etag=etag,
                href=href,
                id=id,
                input_schema=input_schema,
                method=method,
                operation_id=operation_id,
                output_schema_ref=output_schema_ref,
                request_mode=request_mode,
                required_scope=required_scope,
                semantics=semantics,
                source=source,
                target_revision=target_revision,
                verb=verb,
            )

        if d or cls is not DescribeActionsItem:
            describe_actions_item.additional_properties = d
        return describe_actions_item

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
from ..models.describe_actions_item_input_schema import DescribeActionsItemInputSchema
from ..models.describe_actions_item_source import DescribeActionsItemSource
