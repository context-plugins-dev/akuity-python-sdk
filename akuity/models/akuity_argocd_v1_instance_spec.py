from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_agent_permissions_rule import (
    AkuityArgocdV1AgentPermissionsRule,
    AkuityArgocdV1AgentPermissionsRuleDict,
)
from .akuity_argocd_v1_akuity_intelligence_extension import (
    AkuityArgocdV1AkuityIntelligenceExtension,
    AkuityArgocdV1AkuityIntelligenceExtensionDict,
)
from .akuity_argocd_v1_app_in_any_namespace_config import (
    AkuityArgocdV1AppInAnyNamespaceConfig,
    AkuityArgocdV1AppInAnyNamespaceConfigDict,
)
from .akuity_argocd_v1_app_reconciliations_rate_limiting import (
    AkuityArgocdV1AppReconciliationsRateLimiting,
    AkuityArgocdV1AppReconciliationsRateLimitingDict,
)
from .akuity_argocd_v1_app_set_delegate import AkuityArgocdV1AppSetDelegate, AkuityArgocdV1AppSetDelegateDict
from .akuity_argocd_v1_application_set_extension import (
    AkuityArgocdV1ApplicationSetExtension,
    AkuityArgocdV1ApplicationSetExtensionDict,
)
from .akuity_argocd_v1_appset_plugins import AkuityArgocdV1AppsetPlugins, AkuityArgocdV1AppsetPluginsDict
from .akuity_argocd_v1_appset_policy import AkuityArgocdV1AppsetPolicy, AkuityArgocdV1AppsetPolicyDict
from .akuity_argocd_v1_argo_cd_extension_install_entry import (
    AkuityArgocdV1ArgoCdExtensionInstallEntry,
    AkuityArgocdV1ArgoCdExtensionInstallEntryDict,
)
from .akuity_argocd_v1_cluster_addons_extension import (
    AkuityArgocdV1ClusterAddonsExtension,
    AkuityArgocdV1ClusterAddonsExtensionDict,
)
from .akuity_argocd_v1_cluster_customization import (
    AkuityArgocdV1ClusterCustomization,
    AkuityArgocdV1ClusterCustomizationDict,
)
from .akuity_argocd_v1_crossplane_extension import (
    AkuityArgocdV1CrossplaneExtension,
    AkuityArgocdV1CrossplaneExtensionDict,
)
from .akuity_argocd_v1_custom_deprecated_api import (
    AkuityArgocdV1CustomDeprecatedApi,
    AkuityArgocdV1CustomDeprecatedApiDict,
)
from .akuity_argocd_v1_host_aliases import AkuityArgocdV1HostAliases, AkuityArgocdV1HostAliasesDict
from .akuity_argocd_v1_image_updater_delegate import (
    AkuityArgocdV1ImageUpdaterDelegate,
    AkuityArgocdV1ImageUpdaterDelegateDict,
)
from .akuity_argocd_v1_ip_allow_list_entry import AkuityArgocdV1IpAllowListEntry, AkuityArgocdV1IpAllowListEntryDict
from .akuity_argocd_v1_kube_vision_config import AkuityArgocdV1KubeVisionConfig, AkuityArgocdV1KubeVisionConfigDict
from .akuity_argocd_v1_repo_server_delegate import (
    AkuityArgocdV1RepoServerDelegate,
    AkuityArgocdV1RepoServerDelegateDict,
)
from .akuity_argocd_v1_secrets_management_config import (
    AkuityArgocdV1SecretsManagementConfig,
    AkuityArgocdV1SecretsManagementConfigDict,
)


class AkuityArgocdV1InstanceSpec(SdkBaseModel):
    agent_permissions_rules: Optional[list[AkuityArgocdV1AgentPermissionsRule]] = Field(
        default=UNSET, alias="agentPermissionsRules"
    )
    akuity_intelligence_extension: Optional[AkuityArgocdV1AkuityIntelligenceExtension] = Field(
        default=UNSET, alias="akuityIntelligenceExtension"
    )
    app_in_any_namespace_config: Optional[AkuityArgocdV1AppInAnyNamespaceConfig] = Field(
        default=UNSET, alias="appInAnyNamespaceConfig"
    )
    app_reconciliations_rate_limiting: Optional[AkuityArgocdV1AppReconciliationsRateLimiting] = Field(
        default=UNSET, alias="appReconciliationsRateLimiting"
    )
    app_set_delegate: Optional[AkuityArgocdV1AppSetDelegate] = Field(default=UNSET, alias="appSetDelegate")
    application_set_extension: Optional[AkuityArgocdV1ApplicationSetExtension] = Field(
        default=UNSET, alias="applicationSetExtension"
    )
    appset_plugins: Optional[list[AkuityArgocdV1AppsetPlugins]] = Field(default=UNSET, alias="appsetPlugins")
    appset_policy: Optional[AkuityArgocdV1AppsetPolicy] = Field(default=UNSET, alias="appsetPolicy")
    appset_progressive_syncs_enabled: Optional[bool] = Field(default=UNSET, alias="appsetProgressiveSyncsEnabled")
    assistant_extension_enabled: Optional[bool] = Field(default=UNSET, alias="assistantExtensionEnabled")
    audit_extension_enabled: Optional[bool] = Field(default=UNSET, alias="auditExtensionEnabled")
    backend_ip_allow_list_enabled: Optional[bool] = Field(default=UNSET, alias="backendIpAllowListEnabled")
    basepath: Optional[str] = UNSET
    cluster_addons_extension: Optional[AkuityArgocdV1ClusterAddonsExtension] = Field(
        default=UNSET, alias="clusterAddonsExtension"
    )
    cluster_customization_defaults: Optional[AkuityArgocdV1ClusterCustomization] = Field(
        default=UNSET, alias="clusterCustomizationDefaults"
    )
    crossplane_extension: Optional[AkuityArgocdV1CrossplaneExtension] = Field(
        default=UNSET, alias="crossplaneExtension"
    )
    custom_deprecated_apis: Optional[list[AkuityArgocdV1CustomDeprecatedApi]] = Field(
        default=UNSET, alias="customDeprecatedApis"
    )
    declarative_management_enabled: Optional[bool] = Field(default=UNSET, alias="declarativeManagementEnabled")
    extensions: Optional[list[AkuityArgocdV1ArgoCdExtensionInstallEntry]] = UNSET
    fqdn: Optional[str] = UNSET
    host_aliases: Optional[list[AkuityArgocdV1HostAliases]] = Field(default=UNSET, alias="hostAliases")
    image_updater_delegate: Optional[AkuityArgocdV1ImageUpdaterDelegate] = Field(
        default=UNSET, alias="imageUpdaterDelegate"
    )
    image_updater_enabled: Optional[bool] = Field(default=UNSET, alias="imageUpdaterEnabled")
    image_updater_version: Optional[str] = Field(default=UNSET, alias="imageUpdaterVersion")
    ip_allow_list: Optional[list[AkuityArgocdV1IpAllowListEntry]] = Field(default=UNSET, alias="ipAllowList")
    kube_vision_config: Optional[AkuityArgocdV1KubeVisionConfig] = Field(default=UNSET, alias="kubeVisionConfig")
    metrics_ingress_password_hash: Optional[str] = Field(default=UNSET, alias="metricsIngressPasswordHash")
    metrics_ingress_username: Optional[str] = Field(default=UNSET, alias="metricsIngressUsername")
    multi_cluster_k8s_dashboard_enabled: Optional[bool] = Field(default=UNSET, alias="multiClusterK8sDashboardEnabled")
    privileged_notification_cluster: Optional[str] = Field(default=UNSET, alias="privilegedNotificationCluster")
    repo_server_delegate: Optional[AkuityArgocdV1RepoServerDelegate] = Field(default=UNSET, alias="repoServerDelegate")
    secrets: Optional[AkuityArgocdV1SecretsManagementConfig] = UNSET
    subdomain: Optional[str] = UNSET
    sync_history_extension_enabled: Optional[bool] = Field(default=UNSET, alias="syncHistoryExtensionEnabled")


class AkuityArgocdV1InstanceSpecDict(TypedDict):
    agent_permissions_rules: NotRequired[list[AkuityArgocdV1AgentPermissionsRuleDict]]
    akuity_intelligence_extension: NotRequired[AkuityArgocdV1AkuityIntelligenceExtensionDict]
    app_in_any_namespace_config: NotRequired[AkuityArgocdV1AppInAnyNamespaceConfigDict]
    app_reconciliations_rate_limiting: NotRequired[AkuityArgocdV1AppReconciliationsRateLimitingDict]
    app_set_delegate: NotRequired[AkuityArgocdV1AppSetDelegateDict]
    application_set_extension: NotRequired[AkuityArgocdV1ApplicationSetExtensionDict]
    appset_plugins: NotRequired[list[AkuityArgocdV1AppsetPluginsDict]]
    appset_policy: NotRequired[AkuityArgocdV1AppsetPolicyDict]
    appset_progressive_syncs_enabled: NotRequired[bool]
    assistant_extension_enabled: NotRequired[bool]
    audit_extension_enabled: NotRequired[bool]
    backend_ip_allow_list_enabled: NotRequired[bool]
    basepath: NotRequired[str]
    cluster_addons_extension: NotRequired[AkuityArgocdV1ClusterAddonsExtensionDict]
    cluster_customization_defaults: NotRequired[AkuityArgocdV1ClusterCustomizationDict]
    crossplane_extension: NotRequired[AkuityArgocdV1CrossplaneExtensionDict]
    custom_deprecated_apis: NotRequired[list[AkuityArgocdV1CustomDeprecatedApiDict]]
    declarative_management_enabled: NotRequired[bool]
    extensions: NotRequired[list[AkuityArgocdV1ArgoCdExtensionInstallEntryDict]]
    fqdn: NotRequired[str]
    host_aliases: NotRequired[list[AkuityArgocdV1HostAliasesDict]]
    image_updater_delegate: NotRequired[AkuityArgocdV1ImageUpdaterDelegateDict]
    image_updater_enabled: NotRequired[bool]
    image_updater_version: NotRequired[str]
    ip_allow_list: NotRequired[list[AkuityArgocdV1IpAllowListEntryDict]]
    kube_vision_config: NotRequired[AkuityArgocdV1KubeVisionConfigDict]
    metrics_ingress_password_hash: NotRequired[str]
    metrics_ingress_username: NotRequired[str]
    multi_cluster_k8s_dashboard_enabled: NotRequired[bool]
    privileged_notification_cluster: NotRequired[str]
    repo_server_delegate: NotRequired[AkuityArgocdV1RepoServerDelegateDict]
    secrets: NotRequired[AkuityArgocdV1SecretsManagementConfigDict]
    subdomain: NotRequired[str]
    sync_history_extension_enabled: NotRequired[bool]
