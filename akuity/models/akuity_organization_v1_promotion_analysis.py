from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_freight_stage_status import (
    AkuityOrganizationV1FreightStageStatus,
    AkuityOrganizationV1FreightStageStatusDict,
)


class AkuityOrganizationV1PromotionAnalysis(SdkBaseModel):
    commit_diff_url: Optional[str] = Field(default=UNSET, alias="commitDiffUrl")
    current_freight: Optional[str] = Field(default=UNSET, alias="currentFreight")
    decision: Optional[str] = UNSET
    finish_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishTime")
    freight: Optional[str] = UNSET
    freight_stage_statuses: Optional[list[AkuityOrganizationV1FreightStageStatus]] = Field(
        default=UNSET, alias="freightStageStatuses"
    )
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    project: Optional[str] = UNSET
    risk_level: Optional[str] = Field(default=UNSET, alias="riskLevel")
    stage: Optional[str] = UNSET
    summary: Optional[str] = UNSET


class AkuityOrganizationV1PromotionAnalysisDict(TypedDict):
    commit_diff_url: NotRequired[str]
    current_freight: NotRequired[str]
    decision: NotRequired[str]
    finish_time: NotRequired[RFC3339DateTime]
    freight: NotRequired[str]
    freight_stage_statuses: NotRequired[list[AkuityOrganizationV1FreightStageStatusDict]]
    instance_id: NotRequired[str]
    project: NotRequired[str]
    risk_level: NotRequired[str]
    stage: NotRequired[str]
    summary: NotRequired[str]
