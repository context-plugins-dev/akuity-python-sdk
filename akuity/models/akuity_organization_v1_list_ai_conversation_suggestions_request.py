from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)


class AkuityOrganizationV1ListAiConversationSuggestionsRequest(SdkBaseModel):
    contexts: Optional[list[AkuityOrganizationV1AiMessageContext]] = UNSET
    conversation_id: Optional[str] = Field(default=UNSET, alias="conversationId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1ListAiConversationSuggestionsRequestDict(TypedDict):
    contexts: NotRequired[list[AkuityOrganizationV1AiMessageContextDict]]
    conversation_id: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
