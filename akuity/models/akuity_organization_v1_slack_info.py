from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1SlackInfo(SdkBaseModel):
    channel_id: Optional[str] = Field(default=UNSET, alias="channelId")
    channel_name: Optional[str] = Field(default=UNSET, alias="channelName")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    permalink: Optional[str] = UNSET
    thread_id: Optional[str] = Field(default=UNSET, alias="threadId")


class AkuityOrganizationV1SlackInfoDict(TypedDict):
    channel_id: NotRequired[str]
    channel_name: NotRequired[str]
    instance_id: NotRequired[str]
    permalink: NotRequired[str]
    thread_id: NotRequired[str]
