from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AiConversationSuggestion(SdkBaseModel):
    description: Optional[str] = UNSET
    prompt: Optional[str] = UNSET


class AkuityOrganizationV1AiConversationSuggestionDict(TypedDict):
    description: NotRequired[str]
    prompt: NotRequired[str]
