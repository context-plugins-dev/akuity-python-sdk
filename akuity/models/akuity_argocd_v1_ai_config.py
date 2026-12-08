from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_incidents_config import AkuityArgocdV1IncidentsConfig, AkuityArgocdV1IncidentsConfigDict
from .akuity_argocd_v1_runbook import AkuityArgocdV1Runbook, AkuityArgocdV1RunbookDict


class AkuityArgocdV1AiConfig(SdkBaseModel):
    argocd_slack_channels: Optional[list[str]] = Field(default=UNSET, alias="argocdSlackChannels")
    argocd_slack_service: Optional[str] = Field(default=UNSET, alias="argocdSlackService")
    incidents: Optional[AkuityArgocdV1IncidentsConfig] = UNSET
    runbooks: Optional[list[AkuityArgocdV1Runbook]] = UNSET


class AkuityArgocdV1AiConfigDict(TypedDict):
    argocd_slack_channels: NotRequired[list[str]]
    argocd_slack_service: NotRequired[str]
    incidents: NotRequired[AkuityArgocdV1IncidentsConfigDict]
    runbooks: NotRequired[list[AkuityArgocdV1RunbookDict]]
