from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent import AkuityKargoV1KargoAgent, AkuityKargoV1KargoAgentDict


class AkuityKargoV1ListKargoInstanceAgentsResponse(SdkBaseModel):
    agents: Optional[list[AkuityKargoV1KargoAgent]] = UNSET
    total_count: Optional[str] = Field(default=UNSET, alias="totalCount")


class AkuityKargoV1ListKargoInstanceAgentsResponseDict(TypedDict):
    agents: NotRequired[list[AkuityKargoV1KargoAgentDict]]
    total_count: NotRequired[str]
