from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.put_config_settings_body_type_2_instance_edit_edit import PutConfigSettingsBodyType2InstanceEditEdit


T = TypeVar("T", bound="PutConfigSettingsBodyType2InstanceEdit")


@_attrs_define(repr=False)
class PutConfigSettingsBodyType2InstanceEdit:
    """
    Attributes:
        edit (PutConfigSettingsBodyType2InstanceEditEdit):
        id (str):
        kind (str):
        target_revision (str):
    """

    edit: PutConfigSettingsBodyType2InstanceEditEdit

    id: str

    kind: str

    target_revision: str

    def to_dict(self) -> dict[str, Any]:
        edit = self.edit.to_dict()

        id = self.id

        kind = self.kind

        target_revision = self.target_revision

        field_dict: dict[str, Any] = {
            "edit": edit,
            "id": id,
            "kind": kind,
            "target_revision": target_revision,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutConfigSettingsBodyType2InstanceEdit.from_dict requires a mapping")
        d = dict(src_dict)
        edit = PutConfigSettingsBodyType2InstanceEditEdit.from_dict(d.pop("edit"))

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        kind = d.pop("kind")
        if not isinstance(kind, str):
            raise TypeError("Expected a string for kind")

        target_revision = d.pop("target_revision")
        if not isinstance(target_revision, str):
            raise TypeError("Expected a string for target_revision")

        if d:
            raise ValueError("Unexpected fields for PutConfigSettingsBodyType2InstanceEdit")
        if cls is PutConfigSettingsBodyType2InstanceEdit:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            put_config_settings_body_type_2_instance_edit = cls(
                edit,
                id,
                kind,
                target_revision,
            )
        else:
            put_config_settings_body_type_2_instance_edit = cls(
                edit=edit,
                id=id,
                kind=kind,
                target_revision=target_revision,
            )

        return put_config_settings_body_type_2_instance_edit


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_body_type_2_instance_edit_edit import PutConfigSettingsBodyType2InstanceEditEdit
