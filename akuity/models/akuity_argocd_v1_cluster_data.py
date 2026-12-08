from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_auto_scaler_config import AkuityArgocdV1AutoScalerConfig, AkuityArgocdV1AutoScalerConfigDict
from .akuity_argocd_v1_cluster_argo_cd_notifications_settings import (
    AkuityArgocdV1ClusterArgoCdNotificationsSettings,
    AkuityArgocdV1ClusterArgoCdNotificationsSettingsDict,
)
from .akuity_argocd_v1_cluster_compatibility import (
    AkuityArgocdV1ClusterCompatibility,
    AkuityArgocdV1ClusterCompatibilityDict,
)
from .akuity_argocd_v1_direct_cluster_spec import AkuityArgocdV1DirectClusterSpec, AkuityArgocdV1DirectClusterSpecDict
from .akuity_argocd_v1_managed_cluster_config import (
    AkuityArgocdV1ManagedClusterConfig,
    AkuityArgocdV1ManagedClusterConfigDict,
)
from .enums.akuity_argocd_v1_cluster_size import AkuityArgocdV1ClusterSizeOrStr


class AkuityArgocdV1ClusterData(SdkBaseModel):
    annotations: Optional[dict[str, str]] = UNSET
    app_replication: Optional[bool] = Field(default=UNSET, alias="appReplication")
    argocd_notifications_settings: Optional[AkuityArgocdV1ClusterArgoCdNotificationsSettings] = Field(
        default=UNSET, alias="argocdNotificationsSettings"
    )
    auto_upgrade_disabled: Optional[bool] = Field(default=UNSET, alias="autoUpgradeDisabled")
    autoscaler_config: Optional[AkuityArgocdV1AutoScalerConfig] = Field(default=UNSET, alias="autoscalerConfig")
    compatibility: Optional[AkuityArgocdV1ClusterCompatibility] = UNSET
    datadog_annotations_enabled: Optional[bool] = Field(default=UNSET, alias="datadogAnnotationsEnabled")
    direct_cluster_spec: Optional[AkuityArgocdV1DirectClusterSpec] = Field(default=UNSET, alias="directClusterSpec")
    eks_addon_enabled: Optional[bool] = Field(default=UNSET, alias="eksAddonEnabled")
    kustomization: Optional[dict[str, Any]] = UNSET
    labels: Optional[dict[str, str]] = UNSET
    maintenance_mode: Optional[bool] = Field(default=UNSET, alias="maintenanceMode")
    maintenance_mode_expiry: Optional[RFC3339DateTime] = Field(default=UNSET, alias="maintenanceModeExpiry")
    managed_cluster_config: Optional[AkuityArgocdV1ManagedClusterConfig] = Field(
        default=UNSET, alias="managedClusterConfig"
    )
    multi_cluster_k8s_dashboard_enabled: Optional[bool] = Field(default=UNSET, alias="multiClusterK8sDashboardEnabled")
    namespace: Optional[str] = UNSET
    namespace_scoped: Optional[bool] = Field(default=UNSET, alias="namespaceScoped")
    project: Optional[str] = UNSET
    redis_tunneling: Optional[bool] = Field(default=UNSET, alias="redisTunneling")
    server_side_diff_enabled: Optional[bool] = Field(default=UNSET, alias="serverSideDiffEnabled")
    size: Optional[AkuityArgocdV1ClusterSizeOrStr] = UNSET
    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")


class AkuityArgocdV1ClusterDataDict(TypedDict):
    annotations: NotRequired[dict[str, str]]
    app_replication: NotRequired[bool]
    argocd_notifications_settings: NotRequired[AkuityArgocdV1ClusterArgoCdNotificationsSettingsDict]
    auto_upgrade_disabled: NotRequired[bool]
    autoscaler_config: NotRequired[AkuityArgocdV1AutoScalerConfigDict]
    compatibility: NotRequired[AkuityArgocdV1ClusterCompatibilityDict]
    datadog_annotations_enabled: NotRequired[bool]
    direct_cluster_spec: NotRequired[AkuityArgocdV1DirectClusterSpecDict]
    eks_addon_enabled: NotRequired[bool]
    kustomization: NotRequired[dict[str, Any]]
    labels: NotRequired[dict[str, str]]
    maintenance_mode: NotRequired[bool]
    maintenance_mode_expiry: NotRequired[RFC3339DateTime]
    managed_cluster_config: NotRequired[AkuityArgocdV1ManagedClusterConfigDict]
    multi_cluster_k8s_dashboard_enabled: NotRequired[bool]
    namespace: NotRequired[str]
    namespace_scoped: NotRequired[bool]
    project: NotRequired[str]
    redis_tunneling: NotRequired[bool]
    server_side_diff_enabled: NotRequired[bool]
    size: NotRequired[AkuityArgocdV1ClusterSizeOrStr]
    target_version: NotRequired[str]
