from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_slack_info import AkuityOrganizationV1SlackInfo, AkuityOrganizationV1SlackInfoDict


class AkuityOrganizationV1ShareAiConversationResponse(SdkBaseModel):
    slack_info: Optional[AkuityOrganizationV1SlackInfo] = Field(default=UNSET, alias="slackInfo")


class AkuityOrganizationV1ShareAiConversationResponseDict(TypedDict):
    slack_info: NotRequired[AkuityOrganizationV1SlackInfoDict]
