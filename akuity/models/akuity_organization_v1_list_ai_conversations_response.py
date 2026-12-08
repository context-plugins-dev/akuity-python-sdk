from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_conversation import (
    AkuityOrganizationV1AiConversation,
    AkuityOrganizationV1AiConversationDict,
)


class AkuityOrganizationV1ListAiConversationsResponse(SdkBaseModel):
    conversations: Optional[list[AkuityOrganizationV1AiConversation]] = UNSET
    count: Optional[int] = UNSET


class AkuityOrganizationV1ListAiConversationsResponseDict(TypedDict):
    conversations: NotRequired[list[AkuityOrganizationV1AiConversationDict]]
    count: NotRequired[int]
