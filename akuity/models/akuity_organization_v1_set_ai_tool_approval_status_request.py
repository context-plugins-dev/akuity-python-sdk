from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_ai_tool_approval_status import AkuityOrganizationV1AiToolApprovalStatusOrStr


class AkuityOrganizationV1SetAiToolApprovalStatusRequest(SdkBaseModel):
    conversation_id: Optional[str] = Field(default=UNSET, alias="conversationId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    message_id: Optional[str] = Field(default=UNSET, alias="messageId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    status: Optional[AkuityOrganizationV1AiToolApprovalStatusOrStr] = UNSET
    tool_call_id: Optional[str] = Field(default=UNSET, alias="toolCallId")


class AkuityOrganizationV1SetAiToolApprovalStatusRequestDict(TypedDict):
    conversation_id: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    message_id: NotRequired[str]
    organization_id: NotRequired[str]
    status: NotRequired[AkuityOrganizationV1AiToolApprovalStatusOrStr]
    tool_call_id: NotRequired[str]
