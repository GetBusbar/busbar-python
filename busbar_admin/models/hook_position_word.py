from __future__ import annotations

from ..types import StrEnum


class HookPositionWord(StrEnum):
    LAST = "last"

    def __str__(self) -> str:
        return str(self.value)
