from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityArgocdV1SetClusterMaintenanceModeRequest(SdkBaseModel):
    all_clusters: Optional[bool] = Field(default=UNSET, alias="allClusters")
    cluster_names: Optional[list[str]] = Field(default=UNSET, alias="clusterNames")
    expiry: Optional[RFC3339DateTime] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    maintenance_mode: Optional[bool] = Field(default=UNSET, alias="maintenanceMode")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1SetClusterMaintenanceModeRequestDict(TypedDict):
    all_clusters: NotRequired[bool]
    cluster_names: NotRequired[list[str]]
    expiry: NotRequired[RFC3339DateTime]
    instance_id: NotRequired[str]
    maintenance_mode: NotRequired[bool]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
