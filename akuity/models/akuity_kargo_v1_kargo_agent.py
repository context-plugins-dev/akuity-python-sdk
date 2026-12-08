from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_kargo_v1_kargo_agent_data import AkuityKargoV1KargoAgentData, AkuityKargoV1KargoAgentDataDict
from .akuity_kargo_v1_kargo_agent_state import AkuityKargoV1KargoAgentState, AkuityKargoV1KargoAgentStateDict
from .akuity_types_status_health_v1_status import AkuityTypesStatusHealthV1Status, AkuityTypesStatusHealthV1StatusDict
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityKargoV1KargoAgent(SdkBaseModel):
    agent_state: Optional[AkuityKargoV1KargoAgentState] = Field(default=UNSET, alias="agentState")
    data: Optional[AkuityKargoV1KargoAgentData] = UNSET
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    description: Optional[str] = UNSET
    health_status: Optional[AkuityTypesStatusHealthV1Status] = Field(default=UNSET, alias="healthStatus")
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    observed_generation: Optional[str] = Field(default=UNSET, alias="observedGeneration")
    readonly_settings_changed_generation: Optional[str] = Field(
        default=UNSET, alias="readonlySettingsChangedGeneration"
    )
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )


class AkuityKargoV1KargoAgentDict(TypedDict):
    agent_state: NotRequired[AkuityKargoV1KargoAgentStateDict]
    data: NotRequired[AkuityKargoV1KargoAgentDataDict]
    delete_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    health_status: NotRequired[AkuityTypesStatusHealthV1StatusDict]
    id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    observed_generation: NotRequired[str]
    readonly_settings_changed_generation: NotRequired[str]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
