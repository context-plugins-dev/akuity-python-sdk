from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1GetInstanceAgentCommandResponse(SdkBaseModel):
    command: Optional[str] = UNSET


class AkuityKargoV1GetInstanceAgentCommandResponseDict(TypedDict):
    command: NotRequired[str]
