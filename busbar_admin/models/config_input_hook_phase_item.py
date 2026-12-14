from __future__ import annotations

from ..types import StrEnum


class ConfigInputHookPhaseItem(StrEnum):
    CANDIDATE = "candidate"
    OUTPUT = "output"
    REQUEST = "request"
    RESPONSE = "response"
    ROUTING = "routing"

    def __str__(self) -> str:
        return str(self.value)
