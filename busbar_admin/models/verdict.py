from __future__ import annotations

from ..types import StrEnum


class Verdict(StrEnum):
    LANDED = "landed"
    NOT_LANDED = "not_landed"

    def __str__(self) -> str:
        return str(self.value)
