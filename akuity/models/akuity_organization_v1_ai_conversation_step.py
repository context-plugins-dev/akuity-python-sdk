from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.akuity_organization_v1_ai_conversation_step_status import AkuityOrganizationV1AiConversationStepStatusOrStr


class AkuityOrganizationV1AiConversationStep(SdkBaseModel):
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    function_arguments: Optional[str] = Field(default=UNSET, alias="functionArguments")
    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    parent_message_id: Optional[str] = Field(default=UNSET, alias="parentMessageId")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    status: Optional[AkuityOrganizationV1AiConversationStepStatusOrStr] = UNSET
    summary: Optional[str] = UNSET


class AkuityOrganizationV1AiConversationStepDict(TypedDict):
    end_time: NotRequired[RFC3339DateTime]
    function_arguments: NotRequired[str]
    function_name: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    parent_message_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    status: NotRequired[AkuityOrganizationV1AiConversationStepStatusOrStr]
    summary: NotRequired[str]
