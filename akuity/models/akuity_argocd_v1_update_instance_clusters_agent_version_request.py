from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceClustersAgentVersionRequest(SdkBaseModel):
    all_clusters: Optional[bool] = Field(default=UNSET, alias="allClusters")
    cluster_names: Optional[list[str]] = Field(default=UNSET, alias="clusterNames")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    new_version: Optional[str] = Field(default=UNSET, alias="newVersion")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceClustersAgentVersionRequestDict(TypedDict):
    all_clusters: NotRequired[bool]
    cluster_names: NotRequired[list[str]]
    instance_id: NotRequired[str]
    new_version: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
