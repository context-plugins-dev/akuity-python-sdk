from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_agent_resources import AkuityArgocdV1AgentResources, AkuityArgocdV1AgentResourcesDict
from .akuity_types_status_health_v1_agent_aggregated_health_response import (
    AkuityTypesStatusHealthV1AgentAggregatedHealthResponse,
    AkuityTypesStatusHealthV1AgentAggregatedHealthResponseDict,
)
from .enums.akuity_types_status_reconciliation_v1_agent_update_status import (
    AkuityTypesStatusReconciliationV1AgentUpdateStatusOrStr,
)


class AkuityArgocdV1AgentState(SdkBaseModel):
    agent_ids: Optional[list[str]] = Field(default=UNSET, alias="agentIds")
    agent_resources: Optional[AkuityArgocdV1AgentResources] = Field(default=UNSET, alias="agentResources")
    argo_cd_version: Optional[str] = Field(default=UNSET, alias="argoCdVersion")
    last_user_applied_generation: Optional[str] = Field(default=UNSET, alias="lastUserAppliedGeneration")
    observe_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="observeTime")
    status: Optional[AkuityTypesStatusHealthV1AgentAggregatedHealthResponse] = UNSET
    update_status: Optional[AkuityTypesStatusReconciliationV1AgentUpdateStatusOrStr] = Field(
        default=UNSET, alias="updateStatus"
    )
    version: Optional[str] = UNSET


class AkuityArgocdV1AgentStateDict(TypedDict):
    agent_ids: NotRequired[list[str]]
    agent_resources: NotRequired[AkuityArgocdV1AgentResourcesDict]
    argo_cd_version: NotRequired[str]
    last_user_applied_generation: NotRequired[str]
    observe_time: NotRequired[RFC3339DateTime]
    status: NotRequired[AkuityTypesStatusHealthV1AgentAggregatedHealthResponseDict]
    update_status: NotRequired[AkuityTypesStatusReconciliationV1AgentUpdateStatusOrStr]
    version: NotRequired[str]
