from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon import AkuityArgocdV1Addon, AkuityArgocdV1AddonDict


class AkuityArgocdV1UpdateInstanceAddonRequest(SdkBaseModel):
    addon: Optional[AkuityArgocdV1Addon] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceAddonRequestDict(TypedDict):
    addon: NotRequired[AkuityArgocdV1AddonDict]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
