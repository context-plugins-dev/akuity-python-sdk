from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_assistant_message import (
    AkuityOrganizationV1AssistantMessage,
    AkuityOrganizationV1AssistantMessageDict,
)


class AkuityOrganizationV1GetKubernetesAssistantSuggestionResponse(SdkBaseModel):
    messages: Optional[list[AkuityOrganizationV1AssistantMessage]] = UNSET
    state: Optional[str] = UNSET
    suggested_questions: Optional[list[str]] = Field(default=UNSET, alias="suggestedQuestions")


class AkuityOrganizationV1GetKubernetesAssistantSuggestionResponseDict(TypedDict):
    messages: NotRequired[list[AkuityOrganizationV1AssistantMessageDict]]
    state: NotRequired[str]
    suggested_questions: NotRequired[list[str]]
