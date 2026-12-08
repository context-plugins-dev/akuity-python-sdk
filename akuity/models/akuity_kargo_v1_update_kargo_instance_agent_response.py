from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent import AkuityKargoV1KargoAgent, AkuityKargoV1KargoAgentDict


class AkuityKargoV1UpdateKargoInstanceAgentResponse(SdkBaseModel):
    agent: Optional[AkuityKargoV1KargoAgent] = UNSET


class AkuityKargoV1UpdateKargoInstanceAgentResponseDict(TypedDict):
    agent: NotRequired[AkuityKargoV1KargoAgentDict]
