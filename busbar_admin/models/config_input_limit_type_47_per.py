from __future__ import annotations

from ..types import StrEnum


class ConfigInputLimitType47Per(StrEnum):
    DAY = "day"
    HOUR = "hour"
    MINUTE = "minute"
    MONTH = "month"
    TOTAL = "total"

    def __str__(self) -> str:
        return str(self.value)
