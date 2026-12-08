from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateAiConversationFeedbackRequest(SdkBaseModel):
    conversation_id: Optional[str] = Field(default=UNSET, alias="conversationId")
    feedback: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1UpdateAiConversationFeedbackRequestDict(TypedDict):
    conversation_id: NotRequired[str]
    feedback: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
