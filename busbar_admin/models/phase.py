from __future__ import annotations

from ..types import StrEnum


class Phase(StrEnum):
    LLMPRODUCERDRIVE = "LlmProducerDrive"
    MOUNTEDRESPONSEREADY = "MountedResponseReady"

    def __str__(self) -> str:
        return str(self.value)
