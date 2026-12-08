from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_cluster_customization import (
    AkuityArgocdV1ClusterCustomization,
    AkuityArgocdV1ClusterCustomizationDict,
)


class AkuityArgocdV1UpdateInstanceClustersRequest(SdkBaseModel):
    cluster_customizations: Optional[AkuityArgocdV1ClusterCustomization] = Field(
        default=UNSET, alias="clusterCustomizations"
    )
    id: Optional[str] = UNSET
    multi_cluster_k8s_dashboard_enabled: Optional[bool] = Field(default=UNSET, alias="multiClusterK8sDashboardEnabled")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceClustersRequestDict(TypedDict):
    cluster_customizations: NotRequired[AkuityArgocdV1ClusterCustomizationDict]
    id: NotRequired[str]
    multi_cluster_k8s_dashboard_enabled: NotRequired[bool]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
