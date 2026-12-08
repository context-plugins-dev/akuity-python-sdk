from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetAiAssistantUsageStatsRequest(SdkBaseModel):
    instance_id: Optional[list[str]] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityArgocdV1GetAiAssistantUsageStatsRequestDict(TypedDict):
    instance_id: NotRequired[list[str]]
    organization_id: NotRequired[str]
