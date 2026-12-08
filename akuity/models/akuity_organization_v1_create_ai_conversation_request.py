from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)
from .akuity_organization_v1_kargo_promotion_analysis import (
    AkuityOrganizationV1KargoPromotionAnalysis,
    AkuityOrganizationV1KargoPromotionAnalysisDict,
)
from .akuity_organization_v1_scheduled_task import (
    AkuityOrganizationV1ScheduledTask,
    AkuityOrganizationV1ScheduledTaskDict,
)


class AkuityOrganizationV1CreateAiConversationRequest(SdkBaseModel):
    contexts: Optional[list[AkuityOrganizationV1AiMessageContext]] = UNSET
    incident: Optional[bool] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    kargo_promotion_analysis: Optional[AkuityOrganizationV1KargoPromotionAnalysis] = Field(
        default=UNSET, alias="kargoPromotionAnalysis"
    )
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    scheduled_task: Optional[AkuityOrganizationV1ScheduledTask] = Field(default=UNSET, alias="scheduledTask")


class AkuityOrganizationV1CreateAiConversationRequestDict(TypedDict):
    contexts: NotRequired[list[AkuityOrganizationV1AiMessageContextDict]]
    incident: NotRequired[bool]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    kargo_promotion_analysis: NotRequired[AkuityOrganizationV1KargoPromotionAnalysisDict]
    organization_id: NotRequired[str]
    scheduled_task: NotRequired[AkuityOrganizationV1ScheduledTaskDict]
