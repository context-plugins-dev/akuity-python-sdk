from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityKargoV1SetAgentMaintenanceModeRequest(SdkBaseModel):
    agent_names: Optional[list[str]] = Field(default=UNSET, alias="agentNames")
    all_agents: Optional[bool] = Field(default=UNSET, alias="allAgents")
    expiry: Optional[RFC3339DateTime] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    maintenance_mode: Optional[bool] = Field(default=UNSET, alias="maintenanceMode")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1SetAgentMaintenanceModeRequestDict(TypedDict):
    agent_names: NotRequired[list[str]]
    all_agents: NotRequired[bool]
    expiry: NotRequired[RFC3339DateTime]
    instance_id: NotRequired[str]
    maintenance_mode: NotRequired[bool]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
