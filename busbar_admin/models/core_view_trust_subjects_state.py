from __future__ import annotations

from ..types import StrEnum


class CoreViewTrustSubjectsState(StrEnum):
    APPROVED = "approved"
    DRIFTED = "drifted"
    NEW = "new"
    QUARANTINED = "quarantined"
    SAME = "same"

    def __str__(self) -> str:
        return str(self.value)
