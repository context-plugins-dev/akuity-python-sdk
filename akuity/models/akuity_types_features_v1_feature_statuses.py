from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_types_features_v1_feature_status import AkuityTypesFeaturesV1FeatureStatusOrStr


class AkuityTypesFeaturesV1FeatureStatuses(SdkBaseModel):
    ai_assistant_stats: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="aiAssistantStats"
    )
    ai_support_engineer: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="aiSupportEngineer"
    )
    aki_ai_model_selection: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="akiAiModelSelection"
    )
    aki_permission_model: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="akiPermissionModel"
    )
    akuity_argocd_extensions: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="akuityArgocdExtensions"
    )
    app_of_apps: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="appOfApps")
    application_set_controller: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="applicationSetController"
    )
    argocd_agent_state_replication: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdAgentStateReplication"
    )
    argocd_cluster_integration: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdClusterIntegration"
    )
    argocd_custom_domain: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdCustomDomain"
    )
    argocd_custom_styles: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdCustomStyles"
    )
    argocd_custom_subdomain: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdCustomSubdomain"
    )
    argocd_deep_links: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="argocdDeepLinks")
    argocd_flexible_architecture: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdFlexibleArchitecture"
    )
    argocd_ha_control_plane: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdHaControlPlane"
    )
    argocd_sso: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="argocdSso")
    argocd_upbound_integration: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="argocdUpboundIntegration"
    )
    audit_archive: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="auditArchive")
    audit_record_export: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="auditRecordExport"
    )
    autoscaler: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    cluster_autoscaler: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="clusterAutoscaler"
    )
    config_management_plugins: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="configManagementPlugins"
    )
    controller_processor_autoscaling: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="controllerProcessorAutoscaling"
    )
    custom_roles: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="customRoles")
    dragonfly_db: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="dragonflyDb")
    eks_addon: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="eksAddon")
    fleet_management: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="fleetManagement")
    k3s_db_cred_rotation: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="k3sDbCredRotation"
    )
    k3s_proxy_informers: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="k3sProxyInformers"
    )
    k3s_traffic_reduction: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="k3sTrafficReduction"
    )
    kargo: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    kargo_analysis_logs: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="kargoAnalysisLogs"
    )
    kargo_enterprise: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="kargoEnterprise")
    multi_cluster_k8s_dashboard: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="multiClusterK8sDashboard"
    )
    multi_factor_auth: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="multiFactorAuth")
    notification: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    oidc_map: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="oidcMap")
    pgbouncer: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    pgpool: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    redis_traffic_reduction: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="redisTrafficReduction"
    )
    relaxed_cluster_name_validation: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="relaxedClusterNameValidation"
    )
    scoped_api_keys: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="scopedApiKeys")
    secret_management: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(
        default=UNSET, alias="secretManagement"
    )
    shards: Optional[list[str]] = UNSET
    sso: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    team: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET
    ui_extensions_v2: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = Field(default=UNSET, alias="uiExtensionsV2")
    workspaces: Optional[AkuityTypesFeaturesV1FeatureStatusOrStr] = UNSET


class AkuityTypesFeaturesV1FeatureStatusesDict(TypedDict):
    ai_assistant_stats: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    ai_support_engineer: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    aki_ai_model_selection: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    aki_permission_model: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    akuity_argocd_extensions: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    app_of_apps: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    application_set_controller: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_agent_state_replication: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_cluster_integration: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_custom_domain: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_custom_styles: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_custom_subdomain: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_deep_links: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_flexible_architecture: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_ha_control_plane: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_sso: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    argocd_upbound_integration: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    audit_archive: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    audit_record_export: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    autoscaler: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    cluster_autoscaler: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    config_management_plugins: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    controller_processor_autoscaling: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    custom_roles: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    dragonfly_db: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    eks_addon: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    fleet_management: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    k3s_db_cred_rotation: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    k3s_proxy_informers: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    k3s_traffic_reduction: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    kargo: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    kargo_analysis_logs: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    kargo_enterprise: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    multi_cluster_k8s_dashboard: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    multi_factor_auth: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    notification: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    oidc_map: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    pgbouncer: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    pgpool: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    redis_traffic_reduction: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    relaxed_cluster_name_validation: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    scoped_api_keys: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    secret_management: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    shards: NotRequired[list[str]]
    sso: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    team: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    ui_extensions_v2: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
    workspaces: NotRequired[AkuityTypesFeaturesV1FeatureStatusOrStr]
