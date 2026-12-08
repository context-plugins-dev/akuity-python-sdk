from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_ai_conversation_step import (
    AkuityOrganizationV1AiConversationStep,
    AkuityOrganizationV1AiConversationStepDict,
)
from .akuity_organization_v1_ai_message_additional_content import (
    AkuityOrganizationV1AiMessageAdditionalContent,
    AkuityOrganizationV1AiMessageAdditionalContentDict,
)
from .akuity_organization_v1_ai_suggested_change import (
    AkuityOrganizationV1AiSuggestedChange,
    AkuityOrganizationV1AiSuggestedChangeDict,
)


class AkuityOrganizationV1AiMessage(SdkBaseModel):
    additional_content: Optional[list[AkuityOrganizationV1AiMessageAdditionalContent]] = Field(
        default=UNSET, alias="additionalContent"
    )
    content: Optional[str] = UNSET
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    id: Optional[str] = UNSET
    is_scheduled_task_report: Optional[bool] = Field(default=UNSET, alias="isScheduledTaskReport")
    is_useful: Optional[bool] = Field(default=UNSET, alias="isUseful")
    owned_by_me: Optional[bool] = Field(default=UNSET, alias="ownedByMe")
    role: Optional[str] = UNSET
    steps: Optional[list[AkuityOrganizationV1AiConversationStep]] = UNSET
    suggested_changes: Optional[list[AkuityOrganizationV1AiSuggestedChange]] = Field(
        default=UNSET, alias="suggestedChanges"
    )
    thinking_process: Optional[str] = Field(default=UNSET, alias="thinkingProcess")
    username: Optional[str] = UNSET


class AkuityOrganizationV1AiMessageDict(TypedDict):
    additional_content: NotRequired[list[AkuityOrganizationV1AiMessageAdditionalContentDict]]
    content: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
    is_scheduled_task_report: NotRequired[bool]
    is_useful: NotRequired[bool]
    owned_by_me: NotRequired[bool]
    role: NotRequired[str]
    steps: NotRequired[list[AkuityOrganizationV1AiConversationStepDict]]
    suggested_changes: NotRequired[list[AkuityOrganizationV1AiSuggestedChangeDict]]
    thinking_process: NotRequired[str]
    username: NotRequired[str]
