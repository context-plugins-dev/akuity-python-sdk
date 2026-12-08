from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_types_status_health_v1_tenant_phase import AkuityTypesStatusHealthV1TenantPhaseOrStr


class AkuityTypesStatusHealthV1AgentHealthStatus(SdkBaseModel):
    message: Optional[str] = UNSET
    observed_generation: Optional[str] = Field(default=UNSET, alias="observedGeneration")
    status: Optional[AkuityTypesStatusHealthV1TenantPhaseOrStr] = UNSET


class AkuityTypesStatusHealthV1AgentHealthStatusDict(TypedDict):
    message: NotRequired[str]
    observed_generation: NotRequired[str]
    status: NotRequired[AkuityTypesStatusHealthV1TenantPhaseOrStr]
