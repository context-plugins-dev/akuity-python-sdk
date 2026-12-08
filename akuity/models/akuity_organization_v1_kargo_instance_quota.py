from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_instance_quota_summary import (
    AkuityOrganizationV1InstanceQuotaSummary,
    AkuityOrganizationV1InstanceQuotaSummaryDict,
)


class AkuityOrganizationV1KargoInstanceQuota(SdkBaseModel):
    current_stage_count: Optional[int] = Field(default=UNSET, alias="currentStageCount")
    instance: Optional[AkuityOrganizationV1InstanceQuotaSummary] = UNSET
    max_stage_count: Optional[int] = Field(default=UNSET, alias="maxStageCount")


class AkuityOrganizationV1KargoInstanceQuotaDict(TypedDict):
    current_stage_count: NotRequired[int]
    instance: NotRequired[AkuityOrganizationV1InstanceQuotaSummaryDict]
    max_stage_count: NotRequired[int]
