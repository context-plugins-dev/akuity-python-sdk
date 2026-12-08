from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetAiAssistantUsageStatsResponse(SdkBaseModel):
    resolved_conversations: Optional[int] = Field(default=UNSET, alias="resolvedConversations")
    total_conversations: Optional[int] = Field(default=UNSET, alias="totalConversations")


class AkuityArgocdV1GetAiAssistantUsageStatsResponseDict(TypedDict):
    resolved_conversations: NotRequired[int]
    total_conversations: NotRequired[int]
