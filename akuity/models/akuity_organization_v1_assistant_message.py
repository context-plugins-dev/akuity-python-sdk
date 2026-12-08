from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_assistant_tool_call import (
    AkuityOrganizationV1AssistantToolCall,
    AkuityOrganizationV1AssistantToolCallDict,
)


class AkuityOrganizationV1AssistantMessage(SdkBaseModel):
    content: Optional[str] = UNSET
    name: Optional[str] = UNSET
    role: Optional[str] = UNSET
    tool_call_id: Optional[str] = Field(default=UNSET, alias="toolCallId")
    tool_calls: Optional[list[AkuityOrganizationV1AssistantToolCall]] = Field(default=UNSET, alias="toolCalls")


class AkuityOrganizationV1AssistantMessageDict(TypedDict):
    content: NotRequired[str]
    name: NotRequired[str]
    role: NotRequired[str]
    tool_call_id: NotRequired[str]
    tool_calls: NotRequired[list[AkuityOrganizationV1AssistantToolCallDict]]
