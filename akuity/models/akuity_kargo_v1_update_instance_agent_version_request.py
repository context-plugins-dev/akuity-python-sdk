from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1UpdateInstanceAgentVersionRequest(SdkBaseModel):
    agent_names: Optional[list[str]] = Field(default=UNSET, alias="agentNames")
    all_agents: Optional[bool] = Field(default=UNSET, alias="allAgents")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    new_version: Optional[str] = Field(default=UNSET, alias="newVersion")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1UpdateInstanceAgentVersionRequestDict(TypedDict):
    agent_names: NotRequired[list[str]]
    all_agents: NotRequired[bool]
    instance_id: NotRequired[str]
    new_version: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
