from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_argocd_v1_prune_resource_type import AkuityArgocdV1PruneResourceTypeOrStr
from .enums.akuity_types_id_v1_type import AkuityTypesIdV1TypeOrStr


class AkuityArgocdV1ApplyInstanceRequest(SdkBaseModel):
    app_projects: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="appProjects")
    application_set_secret: Optional[dict[str, Any]] = Field(default=UNSET, alias="applicationSetSecret")
    application_sets: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="applicationSets")
    applications: Optional[list[dict[str, Any]]] = UNSET
    argocd: Optional[dict[str, Any]] = UNSET
    argocd_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdConfigmap")
    argocd_known_hosts_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdKnownHostsConfigmap")
    argocd_rbac_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdRbacConfigmap")
    argocd_secret: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdSecret")
    argocd_tls_certs_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdTlsCertsConfigmap")
    clusters: Optional[list[dict[str, Any]]] = UNSET
    config_management_plugins: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="configManagementPlugins")
    id: Optional[str] = UNSET
    id_type: Optional[AkuityTypesIdV1TypeOrStr] = Field(default=UNSET, alias="idType")
    image_updater_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="imageUpdaterConfigmap")
    image_updater_secret: Optional[dict[str, Any]] = Field(default=UNSET, alias="imageUpdaterSecret")
    image_updater_ssh_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="imageUpdaterSshConfigmap")
    notifications_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="notificationsConfigmap")
    notifications_secret: Optional[dict[str, Any]] = Field(default=UNSET, alias="notificationsSecret")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    prune_clusters: Optional[bool] = Field(default=UNSET, alias="pruneClusters")
    prune_repo_credential_secrets: Optional[bool] = Field(default=UNSET, alias="pruneRepoCredentialSecrets")
    prune_resource_types: Optional[list[AkuityArgocdV1PruneResourceTypeOrStr]] = Field(
        default=UNSET, alias="pruneResourceTypes"
    )
    repo_credential_secrets: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="repoCredentialSecrets")
    repo_template_credential_secrets: Optional[list[dict[str, Any]]] = Field(
        default=UNSET, alias="repoTemplateCredentialSecrets"
    )
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1ApplyInstanceRequestDict(TypedDict):
    app_projects: NotRequired[list[dict[str, Any]]]
    application_set_secret: NotRequired[dict[str, Any]]
    application_sets: NotRequired[list[dict[str, Any]]]
    applications: NotRequired[list[dict[str, Any]]]
    argocd: NotRequired[dict[str, Any]]
    argocd_configmap: NotRequired[dict[str, Any]]
    argocd_known_hosts_configmap: NotRequired[dict[str, Any]]
    argocd_rbac_configmap: NotRequired[dict[str, Any]]
    argocd_secret: NotRequired[dict[str, Any]]
    argocd_tls_certs_configmap: NotRequired[dict[str, Any]]
    clusters: NotRequired[list[dict[str, Any]]]
    config_management_plugins: NotRequired[list[dict[str, Any]]]
    id: NotRequired[str]
    id_type: NotRequired[AkuityTypesIdV1TypeOrStr]
    image_updater_configmap: NotRequired[dict[str, Any]]
    image_updater_secret: NotRequired[dict[str, Any]]
    image_updater_ssh_configmap: NotRequired[dict[str, Any]]
    notifications_configmap: NotRequired[dict[str, Any]]
    notifications_secret: NotRequired[dict[str, Any]]
    organization_id: NotRequired[str]
    prune_clusters: NotRequired[bool]
    prune_repo_credential_secrets: NotRequired[bool]
    prune_resource_types: NotRequired[list[AkuityArgocdV1PruneResourceTypeOrStr]]
    repo_credential_secrets: NotRequired[list[dict[str, Any]]]
    repo_template_credential_secrets: NotRequired[list[dict[str, Any]]]
    workspace_id: NotRequired[str]
