from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.put_config_settings_body_type_2_instance_edit import PutConfigSettingsBodyType2InstanceEdit


T = TypeVar("T", bound="PutConfigSettingsBodyType2")


@_attrs_define(repr=False)
class PutConfigSettingsBodyType2:
    """Discovered instance settings edit on the existing config transaction. New dispatch requires one strong current
    config ETag in If-Match and one Idempotency-Key. Omitted settings survive; set replaces complete top-level values;
    null is a value; remove is explicit. Requires current image/schema/source identity. The actual authoring parser,
    secret policy, source binding, typed overlay precedence and runtime validation remain authoritative. Store/secret
    changes can require restart; persisted configuration is not physical activation. Exact method/path/query/body replay
    retains the original outcome; an error receipt is not proof of no effect.

        Attributes:
            instance_edit (PutConfigSettingsBodyType2InstanceEdit):
    """

    instance_edit: PutConfigSettingsBodyType2InstanceEdit

    def to_dict(self) -> dict[str, Any]:
        instance_edit = self.instance_edit.to_dict()

        field_dict: dict[str, Any] = {
            "instance_edit": instance_edit,
        }

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PutConfigSettingsBodyType2.from_dict requires a mapping")
        d = dict(src_dict)
        instance_edit = PutConfigSettingsBodyType2InstanceEdit.from_dict(d.pop("instance_edit"))

        if d:
            raise ValueError("Unexpected fields for PutConfigSettingsBodyType2")
        put_config_settings_body_type_2 = cls(
            instance_edit=instance_edit,
        )

        return put_config_settings_body_type_2


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.put_config_settings_body_type_2_instance_edit import PutConfigSettingsBodyType2InstanceEdit
