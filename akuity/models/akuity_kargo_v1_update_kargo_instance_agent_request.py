from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent_data import AkuityKargoV1KargoAgentData, AkuityKargoV1KargoAgentDataDict


class AkuityKargoV1UpdateKargoInstanceAgentRequest(SdkBaseModel):
    data: Optional[AkuityKargoV1KargoAgentData] = UNSET
    description: Optional[str] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1UpdateKargoInstanceAgentRequestDict(TypedDict):
    data: NotRequired[AkuityKargoV1KargoAgentDataDict]
    description: NotRequired[str]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
