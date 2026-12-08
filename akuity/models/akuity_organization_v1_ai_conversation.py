from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_ai_message import AkuityOrganizationV1AiMessage, AkuityOrganizationV1AiMessageDict
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)
from .akuity_organization_v1_ai_message_runbook import (
    AkuityOrganizationV1AiMessageRunbook,
    AkuityOrganizationV1AiMessageRunbookDict,
)
from .akuity_organization_v1_incident import AkuityOrganizationV1Incident, AkuityOrganizationV1IncidentDict
from .akuity_organization_v1_promotion_analysis import (
    AkuityOrganizationV1PromotionAnalysis,
    AkuityOrganizationV1PromotionAnalysisDict,
)
from .akuity_organization_v1_scheduled_task import (
    AkuityOrganizationV1ScheduledTask,
    AkuityOrganizationV1ScheduledTaskDict,
)
from .akuity_organization_v1_slack_info import AkuityOrganizationV1SlackInfo, AkuityOrganizationV1SlackInfoDict


class AkuityOrganizationV1AiConversation(SdkBaseModel):
    contexts: Optional[list[AkuityOrganizationV1AiMessageContext]] = UNSET
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    feedbacks: Optional[list[str]] = UNSET
    has_user_interactions: Optional[bool] = Field(default=UNSET, alias="hasUserInteractions")
    id: Optional[str] = UNSET
    incident: Optional[AkuityOrganizationV1Incident] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    messages: Optional[list[AkuityOrganizationV1AiMessage]] = UNSET
    owned_by_me: Optional[bool] = Field(default=UNSET, alias="ownedByMe")
    processing: Optional[bool] = UNSET
    processing_error: Optional[str] = Field(default=UNSET, alias="processingError")
    processing_error_is_fatal: Optional[bool] = Field(default=UNSET, alias="processingErrorIsFatal")
    promotion_analysis: Optional[AkuityOrganizationV1PromotionAnalysis] = Field(
        default=UNSET, alias="promotionAnalysis"
    )
    public: Optional[bool] = UNSET
    runbooks: Optional[list[AkuityOrganizationV1AiMessageRunbook]] = UNSET
    scheduled_task: Optional[AkuityOrganizationV1ScheduledTask] = Field(default=UNSET, alias="scheduledTask")
    slack_info: Optional[AkuityOrganizationV1SlackInfo] = Field(default=UNSET, alias="slackInfo")
    suspended: Optional[bool] = UNSET
    title: Optional[str] = UNSET


class AkuityOrganizationV1AiConversationDict(TypedDict):
    contexts: NotRequired[list[AkuityOrganizationV1AiMessageContextDict]]
    create_time: NotRequired[RFC3339DateTime]
    feedbacks: NotRequired[list[str]]
    has_user_interactions: NotRequired[bool]
    id: NotRequired[str]
    incident: NotRequired[AkuityOrganizationV1IncidentDict]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
    messages: NotRequired[list[AkuityOrganizationV1AiMessageDict]]
    owned_by_me: NotRequired[bool]
    processing: NotRequired[bool]
    processing_error: NotRequired[str]
    processing_error_is_fatal: NotRequired[bool]
    promotion_analysis: NotRequired[AkuityOrganizationV1PromotionAnalysisDict]
    public: NotRequired[bool]
    runbooks: NotRequired[list[AkuityOrganizationV1AiMessageRunbookDict]]
    scheduled_task: NotRequired[AkuityOrganizationV1ScheduledTaskDict]
    slack_info: NotRequired[AkuityOrganizationV1SlackInfoDict]
    suspended: NotRequired[bool]
    title: NotRequired[str]
