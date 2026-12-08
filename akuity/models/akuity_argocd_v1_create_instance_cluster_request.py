from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_data import AkuityArgocdV1ClusterData, AkuityArgocdV1ClusterDataDict


class AkuityArgocdV1CreateInstanceClusterRequest(SdkBaseModel):
    data: Optional[AkuityArgocdV1ClusterData] = UNSET
    description: Optional[str] = UNSET
    force: Optional[bool] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    namespace_scoped: Optional[bool] = Field(default=UNSET, alias="namespaceScoped")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    upsert: Optional[bool] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1CreateInstanceClusterRequestDict(TypedDict):
    data: NotRequired[AkuityArgocdV1ClusterDataDict]
    description: NotRequired[str]
    force: NotRequired[bool]
    instance_id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    namespace_scoped: NotRequired[bool]
    organization_id: NotRequired[str]
    upsert: NotRequired[bool]
    workspace_id: NotRequired[str]
