from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_ai_message_additional_content_type import (
    AkuityOrganizationV1AiMessageAdditionalContentTypeOrStr,
)


class AkuityOrganizationV1AiMessageAdditionalContent(SdkBaseModel):
    button_prompt: Optional[str] = Field(default=UNSET, alias="buttonPrompt")
    button_title: Optional[str] = Field(default=UNSET, alias="buttonTitle")
    content: Optional[str] = UNSET
    content_title: Optional[str] = Field(default=UNSET, alias="contentTitle")
    type_: Optional[AkuityOrganizationV1AiMessageAdditionalContentTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityOrganizationV1AiMessageAdditionalContentDict(TypedDict):
    button_prompt: NotRequired[str]
    button_title: NotRequired[str]
    content: NotRequired[str]
    content_title: NotRequired[str]
    type_: NotRequired[AkuityOrganizationV1AiMessageAdditionalContentTypeOrStr]
