from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_data import AkuityArgocdV1ClusterData, AkuityArgocdV1ClusterDataDict


class AkuityArgocdV1UpdateInstanceClusterRequest(SdkBaseModel):
    data: Optional[AkuityArgocdV1ClusterData] = UNSET
    description: Optional[str] = UNSET
    force: Optional[bool] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceClusterRequestDict(TypedDict):
    data: NotRequired[AkuityArgocdV1ClusterDataDict]
    description: NotRequired[str]
    force: NotRequired[bool]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
