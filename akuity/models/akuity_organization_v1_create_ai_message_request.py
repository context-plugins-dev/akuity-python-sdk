from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_message_context import (
    AkuityOrganizationV1AiMessageContext,
    AkuityOrganizationV1AiMessageContextDict,
)
from .akuity_organization_v1_ai_message_runbook import (
    AkuityOrganizationV1AiMessageRunbook,
    AkuityOrganizationV1AiMessageRunbookDict,
)


class AkuityOrganizationV1CreateAiMessageRequest(SdkBaseModel):
    content: Optional[str] = UNSET
    contexts: Optional[list[AkuityOrganizationV1AiMessageContext]] = UNSET
    conversation_id: Optional[str] = Field(default=UNSET, alias="conversationId")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    runbooks: Optional[list[AkuityOrganizationV1AiMessageRunbook]] = UNSET


class AkuityOrganizationV1CreateAiMessageRequestDict(TypedDict):
    content: NotRequired[str]
    contexts: NotRequired[list[AkuityOrganizationV1AiMessageContextDict]]
    conversation_id: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    runbooks: NotRequired[list[AkuityOrganizationV1AiMessageRunbookDict]]
