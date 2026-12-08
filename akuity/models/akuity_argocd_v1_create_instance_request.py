from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1CreateInstanceRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    shard: Optional[str] = UNSET
    version: Optional[str] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1CreateInstanceRequestDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    shard: NotRequired[str]
    version: NotRequired[str]
    workspace_id: NotRequired[str]
