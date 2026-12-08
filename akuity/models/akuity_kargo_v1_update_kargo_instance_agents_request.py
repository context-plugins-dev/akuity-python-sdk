from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent_customization import (
    AkuityKargoV1KargoAgentCustomization,
    AkuityKargoV1KargoAgentCustomizationDict,
)


class AkuityKargoV1UpdateKargoInstanceAgentsRequest(SdkBaseModel):
    agent_customizations: Optional[AkuityKargoV1KargoAgentCustomization] = Field(
        default=UNSET, alias="agentCustomizations"
    )
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1UpdateKargoInstanceAgentsRequestDict(TypedDict):
    agent_customizations: NotRequired[AkuityKargoV1KargoAgentCustomizationDict]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
