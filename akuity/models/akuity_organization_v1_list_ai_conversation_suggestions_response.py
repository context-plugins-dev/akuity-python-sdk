from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_ai_conversation_suggestion import (
    AkuityOrganizationV1AiConversationSuggestion,
    AkuityOrganizationV1AiConversationSuggestionDict,
)


class AkuityOrganizationV1ListAiConversationSuggestionsResponse(SdkBaseModel):
    suggestions: Optional[list[AkuityOrganizationV1AiConversationSuggestion]] = UNSET


class AkuityOrganizationV1ListAiConversationSuggestionsResponseDict(TypedDict):
    suggestions: NotRequired[list[AkuityOrganizationV1AiConversationSuggestionDict]]
