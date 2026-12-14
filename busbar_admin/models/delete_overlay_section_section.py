from __future__ import annotations

from ..types import StrEnum


class DeleteOverlaySectionSection(StrEnum):
    EXPORT = "export"
    GROUPS = "groups"
    HOOKS = "hooks"
    IDENTITY_PROVIDERS = "identity-providers"
    PLUGIN_VERSIONS = "plugin_versions"
    ROOT = "root"

    def __str__(self) -> str:
        return str(self.value)
