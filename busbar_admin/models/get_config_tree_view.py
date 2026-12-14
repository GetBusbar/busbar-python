from __future__ import annotations

from ..types import StrEnum


class GetConfigTreeView(StrEnum):
    DECLARED = "declared"
    EFFECTIVE = "effective"

    def __str__(self) -> str:
        return str(self.value)
