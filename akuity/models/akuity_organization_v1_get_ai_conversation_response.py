from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_conversation import (
    AkuityOrganizationV1AiConversation,
    AkuityOrganizationV1AiConversationDict,
)


class AkuityOrganizationV1GetAiConversationResponse(SdkBaseModel):
    conversation: Optional[AkuityOrganizationV1AiConversation] = UNSET


class AkuityOrganizationV1GetAiConversationResponseDict(TypedDict):
    conversation: NotRequired[AkuityOrganizationV1AiConversationDict]
