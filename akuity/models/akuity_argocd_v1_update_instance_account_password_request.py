from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceAccountPasswordRequest(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    password: Optional[str] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceAccountPasswordRequestDict(TypedDict):
    instance_id: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    password: NotRequired[str]
    workspace_id: NotRequired[str]
