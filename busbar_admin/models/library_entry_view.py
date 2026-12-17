from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import to_standard_json

if TYPE_CHECKING:
    from ..models.insecure_transport_view import InsecureTransportView
    from ..models.library_credential_view_type_0 import LibraryCredentialViewType0
    from ..models.library_credential_view_type_1 import LibraryCredentialViewType1
    from ..models.library_credential_view_type_2 import LibraryCredentialViewType2
    from ..models.library_references_view import LibraryReferencesView


T = TypeVar("T", bound="LibraryEntryView")


def _parse_credential(
    data: object,
) -> LibraryCredentialViewType0 | LibraryCredentialViewType1 | LibraryCredentialViewType2:
    _matched: Any = None
    _match_count = 0
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "binding" in data:
            componentsschemas_library_credential_view_type_0 = LibraryCredentialViewType0.from_dict(data)

            _matched = componentsschemas_library_credential_view_type_0
            _match_count += 1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "binding" in data:
            componentsschemas_library_credential_view_type_1 = LibraryCredentialViewType1.from_dict(data)

            _matched = componentsschemas_library_credential_view_type_1
            _match_count += 1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "binding" in data and "instance" in data:
            componentsschemas_library_credential_view_type_2 = LibraryCredentialViewType2.from_dict(data)

            _matched = componentsschemas_library_credential_view_type_2
            _match_count += 1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _match_count == 1:
        return _matched
    if _match_count > 1:
        raise ValueError("Ambiguous value for credential")
    if _last_err is not None:
        raise ValueError("Invalid value for credential") from _last_err
    raise ValueError("Invalid value for credential")


def _parse_host(data: object) -> None | str:
    if data is None:
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for host")
    return cast("None | str", data)


def _parse_insecure_transport(data: object) -> InsecureTransportView | None:
    if data is None:
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "accept" in data and "reason" in data:
            insecure_transport_type_0 = InsecureTransportView.from_dict(data)

            return insecure_transport_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for insecure_transport") from _last_err
    raise ValueError("Invalid value for insecure_transport")


@_attrs_define(repr=False)
class LibraryEntryView:
    """One entry of the effective connection library (the `library` member of `GET /api/v1/admin/config`,
    PV-12): how the operator reads a `providers:` entry, deployed or shipped only. The protocol is the
    opaque word; which plane declares it is NOT repeated here (join it to the `provider_protocols` each
    plane's describe states). Never a credential reference or a resolved secret, never a URL path or
    query, no plane vocabulary.

        Attributes:
            allow_private (bool): The operator's private-reach consent for this entry.
            credential (LibraryCredentialViewType0 | LibraryCredentialViewType1 | LibraryCredentialViewType2): How a library
                entry's credential is bound (D25).
            deployed (bool): Stated in the operator's document (`true`), or shipped in the catalog only (`false`).
            host (None | str): `scheme://host` of the entry's destination: no userinfo, port, path or query. Null for a
                command entry.
            insecure_transport (InsecureTransportView | None): The operator's acceptance of an insecure transport for this
                entry; null when none.
            name (str):
            protocol (str): The protocol-family word the entry speaks.
            references (LibraryReferencesView): The registrations naming a library entry: how many, and their paths under
                the owning plane's
                config block.
    """

    allow_private: bool

    credential: LibraryCredentialViewType0 | LibraryCredentialViewType1 | LibraryCredentialViewType2

    deployed: bool

    host: None | str

    insecure_transport: InsecureTransportView | None

    name: str

    protocol: str

    references: LibraryReferencesView

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allow_private = self.allow_private

        credential: dict[str, Any]
        credential = self.credential.to_dict()

        deployed = self.deployed

        host: None | str
        host = self.host

        insecure_transport: dict[str, Any] | None
        if isinstance(self.insecure_transport, InsecureTransportView):
            insecure_transport = self.insecure_transport.to_dict()
        else:
            insecure_transport = self.insecure_transport

        name = self.name

        protocol = self.protocol

        references = self.references.to_dict()

        field_dict: dict[str, Any] = dict(self.additional_properties)
        field_dict["allow_private"] = allow_private
        field_dict["credential"] = credential
        field_dict["deployed"] = deployed
        field_dict["host"] = host
        field_dict["insecure_transport"] = insecure_transport
        field_dict["name"] = name
        field_dict["protocol"] = protocol
        field_dict["references"] = references

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("LibraryEntryView.from_dict requires a mapping")
        d = dict(src_dict)
        allow_private = d.pop("allow_private")
        if not isinstance(allow_private, bool):
            raise TypeError("Expected a boolean for allow_private")

        credential = _parse_credential(d.pop("credential"))

        deployed = d.pop("deployed")
        if not isinstance(deployed, bool):
            raise TypeError("Expected a boolean for deployed")

        host = _parse_host(d.pop("host"))

        insecure_transport = _parse_insecure_transport(d.pop("insecure_transport"))

        name = d.pop("name")
        if not isinstance(name, str):
            raise TypeError("Expected a string for name")

        protocol = d.pop("protocol")
        if not isinstance(protocol, str):
            raise TypeError("Expected a string for protocol")

        references = LibraryReferencesView.from_dict(d.pop("references"))

        if cls is LibraryEntryView:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            library_entry_view = cls(
                allow_private,
                credential,
                deployed,
                host,
                insecure_transport,
                name,
                protocol,
                references,
            )
        else:
            library_entry_view = cls(
                allow_private=allow_private,
                credential=credential,
                deployed=deployed,
                host=host,
                insecure_transport=insecure_transport,
                name=name,
                protocol=protocol,
                references=references,
            )

        if d or cls is not LibraryEntryView:
            library_entry_view.additional_properties = d
        return library_entry_view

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
from ..models.insecure_transport_view import InsecureTransportView
from ..models.library_credential_view_type_0 import LibraryCredentialViewType0
from ..models.library_credential_view_type_1 import LibraryCredentialViewType1
from ..models.library_credential_view_type_2 import LibraryCredentialViewType2
from ..models.library_references_view import LibraryReferencesView
