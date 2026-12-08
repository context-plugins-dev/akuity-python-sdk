from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance import AkuityArgocdV1Instance, AkuityArgocdV1InstanceDict


class AkuityArgocdV1UpdateInstanceRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    instance: Optional[AkuityArgocdV1Instance] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceRequestDict(TypedDict):
    id: NotRequired[str]
    instance: NotRequired[AkuityArgocdV1InstanceDict]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
