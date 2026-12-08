from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AssistantToolCall(SdkBaseModel):
    arguments: Optional[str] = UNSET
    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    id: Optional[str] = UNSET


class AkuityOrganizationV1AssistantToolCallDict(TypedDict):
    arguments: NotRequired[str]
    function_name: NotRequired[str]
    id: NotRequired[str]
