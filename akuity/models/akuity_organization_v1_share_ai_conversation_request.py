from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ShareAiConversationRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    slack_channel_name: Optional[str] = Field(default=UNSET, alias="slackChannelName")


class AkuityOrganizationV1ShareAiConversationRequestDict(TypedDict):
    id: NotRequired[str]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    slack_channel_name: NotRequired[str]
