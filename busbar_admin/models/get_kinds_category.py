from __future__ import annotations

from ..types import StrEnum


class GetKindsCategory(StrEnum):
    AUTH = "auth"
    CORE = "core"
    EXPORT = "export"
    HOOK = "hook"
    PLANE = "plane"
    SECRET = "secret"
    STORE = "store"
    TRANSPORT = "transport"

    def __str__(self) -> str:
        return str(self.value)
