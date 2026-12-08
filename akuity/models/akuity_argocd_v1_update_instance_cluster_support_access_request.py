from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceClusterSupportAccessRequest(SdkBaseModel):
    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    enable: Optional[bool] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceClusterSupportAccessRequestDict(TypedDict):
    duration_seconds: NotRequired[int]
    enable: NotRequired[bool]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
