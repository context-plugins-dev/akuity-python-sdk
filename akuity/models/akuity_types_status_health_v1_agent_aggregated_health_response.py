from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_types_status_health_v1_agent_health_status import (
    AkuityTypesStatusHealthV1AgentHealthStatus,
    AkuityTypesStatusHealthV1AgentHealthStatusDict,
)
from .enums.akuity_types_status_health_v1_tenant_phase import AkuityTypesStatusHealthV1TenantPhaseOrStr


class AkuityTypesStatusHealthV1AgentAggregatedHealthResponse(SdkBaseModel):
    degraded: Optional[dict[str, AkuityTypesStatusHealthV1AgentHealthStatus]] = UNSET
    healthy: Optional[dict[str, AkuityTypesStatusHealthV1AgentHealthStatus]] = UNSET
    min_observed_generation: Optional[str] = Field(default=UNSET, alias="minObservedGeneration")
    priority_status: Optional[AkuityTypesStatusHealthV1TenantPhaseOrStr] = Field(default=UNSET, alias="priorityStatus")
    progressing: Optional[dict[str, AkuityTypesStatusHealthV1AgentHealthStatus]] = UNSET
    unknown: Optional[dict[str, AkuityTypesStatusHealthV1AgentHealthStatus]] = UNSET


class AkuityTypesStatusHealthV1AgentAggregatedHealthResponseDict(TypedDict):
    degraded: NotRequired[dict[str, AkuityTypesStatusHealthV1AgentHealthStatusDict]]
    healthy: NotRequired[dict[str, AkuityTypesStatusHealthV1AgentHealthStatusDict]]
    min_observed_generation: NotRequired[str]
    priority_status: NotRequired[AkuityTypesStatusHealthV1TenantPhaseOrStr]
    progressing: NotRequired[dict[str, AkuityTypesStatusHealthV1AgentHealthStatusDict]]
    unknown: NotRequired[dict[str, AkuityTypesStatusHealthV1AgentHealthStatusDict]]
