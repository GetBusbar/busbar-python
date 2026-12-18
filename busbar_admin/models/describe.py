from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.describe_actions_item import DescribeActionsItem
    from ..models.describe_config_schema_type_0 import DescribeConfigSchemaType0
    from ..models.describe_health_item import DescribeHealthItem
    from ..models.describe_labels import DescribeLabels
    from ..models.describe_links_item import DescribeLinksItem
    from ..models.describe_management import DescribeManagement
    from ..models.describe_plugin_type_0 import DescribePluginType0
    from ..models.describe_provider_schema import DescribeProviderSchema
    from ..models.describe_runtime_type_0 import DescribeRuntimeType0
    from ..models.describe_state_schema_type_0 import DescribeStateSchemaType0
    from ..models.describe_views_item import DescribeViewsItem


T = TypeVar("T", bound="Describe")


def _parse_config_schema(data: object) -> DescribeConfigSchemaType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            config_schema_type_0 = DescribeConfigSchemaType0.from_dict(data)

            return config_schema_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for config_schema") from _last_err
    raise ValueError("Invalid value for config_schema")


def _parse_plugin(data: object) -> DescribePluginType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            plugin_type_0 = DescribePluginType0.from_dict(data)

            return plugin_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for plugin") from _last_err
    raise ValueError("Invalid value for plugin")


def _parse_runtime(data: object) -> DescribeRuntimeType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            runtime_type_0 = DescribeRuntimeType0.from_dict(data)

            return runtime_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for runtime") from _last_err
    raise ValueError("Invalid value for runtime")


def _parse_state_schema(data: object) -> DescribeStateSchemaType0 | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            state_schema_type_0 = DescribeStateSchemaType0.from_dict(data)

            return state_schema_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for state_schema") from _last_err
    raise ValueError("Invalid value for state_schema")


@_attrs_define(repr=False)
class Describe:
    """
    Attributes:
        actions (list[DescribeActionsItem]):
        config (Any): The instance's configuration under the secret rule: a secret position is {set, secret_ref}
        config_schema (DescribeConfigSchemaType0 | None):
        etag (str):
        health (list[DescribeHealthItem]):
        id (str):
        labels (DescribeLabels):
        links (list[DescribeLinksItem]):
        management (DescribeManagement): Availability describes a source mapping, not permission or guaranteed
            writability. Lifecycle schema is not the complete raw authoring grammar; source/precedence is revalidated at
            commit.
        name (str):
        plugin (DescribePluginType0 | None):
        runtime (DescribeRuntimeType0 | None): Closed and core-written for a plugin instance: settings, watchdog,
            crossings, dispatch, open, records, scrub, plane (each null where it does not apply); null for a core instance
        state (Any): The instance's own state answer; null before it has one
        state_schema (DescribeStateSchemaType0 | None):
        views (list[DescribeViewsItem]):
        provider_protocols (list[str] | Unset): A plane instance only: the words a provider entry's `protocol` names
            this plane by, as the plane's image states them (its protocol words, in describe order), each once; empty when
            it states none. A word two planes state is listed on both. Absent on any other instance
        provider_schema (DescribeProviderSchema | Unset): The JSON schema the running plane image declares for its keys
            in a provider entry. Omitted when the instance has no such declaration.
    """

    actions: list[DescribeActionsItem]

    config: Any

    config_schema: DescribeConfigSchemaType0 | None

    etag: str

    health: list[DescribeHealthItem]

    id: str

    labels: DescribeLabels

    links: list[DescribeLinksItem]

    management: DescribeManagement

    name: str

    plugin: DescribePluginType0 | None

    runtime: DescribeRuntimeType0 | None

    state: Any

    state_schema: DescribeStateSchemaType0 | None

    views: list[DescribeViewsItem]

    provider_protocols: list[str] | Unset = UNSET

    provider_schema: DescribeProviderSchema | Unset = UNSET

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def __attrs_post_init__(self) -> None:
        if not isinstance(self.actions, list):
            raise TypeError("Expected a list for actions")
        if len(self.actions) > 1:
            raise ValueError("actions must contain at most 1 item(s)")

    def to_dict(self) -> dict[str, Any]:
        if not isinstance(self.actions, list):
            raise TypeError("Expected a list for actions")
        if len(self.actions) > 1:
            raise ValueError("actions must contain at most 1 item(s)")
        actions = [actions_item_data.to_dict() for actions_item_data in self.actions]

        config = self.config

        config_schema: dict[str, Any] | None
        if isinstance(self.config_schema, DescribeConfigSchemaType0):
            config_schema = self.config_schema.to_dict()
        else:
            config_schema = self.config_schema

        etag = self.etag

        health = [health_item_data.to_dict() for health_item_data in self.health]

        id = self.id

        labels = self.labels.to_dict()

        links = [links_item_data.to_dict() for links_item_data in self.links]

        management = self.management.to_dict()

        name = self.name

        plugin: dict[str, Any] | None
        if isinstance(self.plugin, DescribePluginType0):
            plugin = self.plugin.to_dict()
        else:
            plugin = self.plugin

        runtime: dict[str, Any] | None
        if isinstance(self.runtime, DescribeRuntimeType0):
            runtime = self.runtime.to_dict()
        else:
            runtime = self.runtime

        state = self.state

        state_schema: dict[str, Any] | None
        if isinstance(self.state_schema, DescribeStateSchemaType0):
            state_schema = self.state_schema.to_dict()
        else:
            state_schema = self.state_schema

        views = [views_item_data.to_dict() for views_item_data in self.views]

        provider_protocols: list[str] | Unset = UNSET
        if not isinstance(self.provider_protocols, Unset):
            provider_protocols = self.provider_protocols

        provider_schema: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider_schema, Unset):
            provider_schema = self.provider_schema.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["actions"] = actions
        field_dict["config"] = config
        field_dict["config_schema"] = config_schema
        field_dict["etag"] = etag
        field_dict["health"] = health
        field_dict["id"] = id
        field_dict["labels"] = labels
        field_dict["links"] = links
        field_dict["management"] = management
        field_dict["name"] = name
        field_dict["plugin"] = plugin
        field_dict["runtime"] = runtime
        field_dict["state"] = state
        field_dict["state_schema"] = state_schema
        field_dict["views"] = views
        if not isinstance(provider_protocols, Unset):
            field_dict["provider_protocols"] = provider_protocols
        if not isinstance(provider_schema, Unset):
            field_dict["provider_schema"] = provider_schema

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("Describe.from_dict requires a mapping")
        d = dict(src_dict)
        _actions = d.pop("actions")
        if not isinstance(_actions, list):
            raise TypeError("Expected a list for actions")
        actions = [DescribeActionsItem.from_dict(actions_item_data) for actions_item_data in _actions]

        if len(actions) > 1:
            raise ValueError("actions must contain at most 1 item(s)")

        config = d.pop("config")

        config_schema = _parse_config_schema(d.pop("config_schema"))

        etag = d.pop("etag")
        if not isinstance(etag, str):
            raise TypeError("Expected a string for etag")

        _health = d.pop("health")
        if not isinstance(_health, list):
            raise TypeError("Expected a list for health")
        health = [DescribeHealthItem.from_dict(health_item_data) for health_item_data in _health]

        id = d.pop("id")
        if not isinstance(id, str):
            raise TypeError("Expected a string for id")

        labels = DescribeLabels.from_dict(d.pop("labels"))

        _links = d.pop("links")
        if not isinstance(_links, list):
            raise TypeError("Expected a list for links")
        links = [DescribeLinksItem.from_dict(links_item_data) for links_item_data in _links]

        management = DescribeManagement.from_dict(d.pop("management"))

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        plugin = _parse_plugin(d.pop("plugin"))

        runtime = _parse_runtime(d.pop("runtime"))

        state = d.pop("state")

        state_schema = _parse_state_schema(d.pop("state_schema"))

        _views = d.pop("views")
        if not isinstance(_views, list):
            raise TypeError("Expected a list for views")
        views = [DescribeViewsItem.from_dict(views_item_data) for views_item_data in _views]

        _provider_protocols = d.pop("provider_protocols", UNSET)
        provider_protocols: list[str] | Unset = UNSET
        if _provider_protocols is not UNSET:
            if not isinstance(_provider_protocols, list):
                raise TypeError("Expected a list for provider_protocols")
            if not all(isinstance(item, str) for item in _provider_protocols):
                raise TypeError("Invalid list element for provider_protocols")
            provider_protocols = cast("list[str]", _provider_protocols)

        _provider_schema = d.pop("provider_schema", UNSET)
        provider_schema: DescribeProviderSchema | Unset
        if isinstance(_provider_schema, Unset):
            provider_schema = UNSET
        else:
            provider_schema = DescribeProviderSchema.from_dict(_provider_schema)

        if cls is Describe:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            describe = cls(
                actions,
                config,
                config_schema,
                etag,
                health,
                id,
                labels,
                links,
                management,
                name,
                plugin,
                runtime,
                state,
                state_schema,
                views,
                provider_protocols,
                provider_schema,
            )
        else:
            describe = cls(
                actions=actions,
                config=config,
                config_schema=config_schema,
                etag=etag,
                health=health,
                id=id,
                labels=labels,
                links=links,
                management=management,
                name=name,
                plugin=plugin,
                runtime=runtime,
                state=state,
                state_schema=state_schema,
                views=views,
                provider_protocols=provider_protocols,
                provider_schema=provider_schema,
            )

        if d or cls is not Describe:
            describe.additional_properties = d
        return describe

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
from ..models.describe_actions_item import DescribeActionsItem
from ..models.describe_config_schema_type_0 import DescribeConfigSchemaType0
from ..models.describe_health_item import DescribeHealthItem
from ..models.describe_labels import DescribeLabels
from ..models.describe_links_item import DescribeLinksItem
from ..models.describe_management import DescribeManagement
from ..models.describe_plugin_type_0 import DescribePluginType0
from ..models.describe_provider_schema import DescribeProviderSchema
from ..models.describe_runtime_type_0 import DescribeRuntimeType0
from ..models.describe_state_schema_type_0 import DescribeStateSchemaType0
from ..models.describe_views_item import DescribeViewsItem
