from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateAiMessageFeedbackRequest(SdkBaseModel):
    conversation_id: Optional[str] = Field(default=UNSET, alias="conversationId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    is_useful: Optional[bool] = Field(default=UNSET, alias="isUseful")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    message_id: Optional[str] = Field(default=UNSET, alias="messageId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1UpdateAiMessageFeedbackRequestDict(TypedDict):
    conversation_id: NotRequired[str]
    instance_id: NotRequired[str]
    is_useful: NotRequired[bool]
    kargo_instance_id: NotRequired[str]
    message_id: NotRequired[str]
    organization_id: NotRequired[str]
