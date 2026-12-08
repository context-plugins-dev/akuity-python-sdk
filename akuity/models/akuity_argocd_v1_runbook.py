from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_target_selector import AkuityArgocdV1TargetSelector, AkuityArgocdV1TargetSelectorDict


class AkuityArgocdV1Runbook(SdkBaseModel):
    applied_to: Optional[AkuityArgocdV1TargetSelector] = Field(default=UNSET, alias="appliedTo")
    content: Optional[str] = UNSET
    name: Optional[str] = UNSET
    slack_channel_names: Optional[list[str]] = Field(default=UNSET, alias="slackChannelNames")


class AkuityArgocdV1RunbookDict(TypedDict):
    applied_to: NotRequired[AkuityArgocdV1TargetSelectorDict]
    content: NotRequired[str]
    name: NotRequired[str]
    slack_channel_names: NotRequired[list[str]]
