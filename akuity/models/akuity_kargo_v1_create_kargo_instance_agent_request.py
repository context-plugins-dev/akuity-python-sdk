from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent_data import AkuityKargoV1KargoAgentData, AkuityKargoV1KargoAgentDataDict


class AkuityKargoV1CreateKargoInstanceAgentRequest(SdkBaseModel):
    data: Optional[AkuityKargoV1KargoAgentData] = UNSET
    description: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    upsert: Optional[bool] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1CreateKargoInstanceAgentRequestDict(TypedDict):
    data: NotRequired[AkuityKargoV1KargoAgentDataDict]
    description: NotRequired[str]
    instance_id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    organization_id: NotRequired[str]
    upsert: NotRequired[bool]
    workspace_id: NotRequired[str]
