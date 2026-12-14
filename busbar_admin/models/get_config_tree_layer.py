from __future__ import annotations

from ..types import StrEnum


class GetConfigTreeLayer(StrEnum):
    BASE = "base"
    MERGED = "merged"
    OVERLAY = "overlay"

    def __str__(self) -> str:
        return str(self.value)
