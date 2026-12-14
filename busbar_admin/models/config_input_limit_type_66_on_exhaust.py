from __future__ import annotations

from ..types import StrEnum


class ConfigInputLimitType66OnExhaust(StrEnum):
    BLOCK = "block"
    DOWNGRADE = "downgrade"

    def __str__(self) -> str:
        return str(self.value)
