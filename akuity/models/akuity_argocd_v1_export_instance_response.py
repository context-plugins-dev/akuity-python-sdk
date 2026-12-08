from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ExportInstanceResponse(SdkBaseModel):
    app_projects: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="appProjects")
    application_sets: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="applicationSets")
    applications: Optional[list[dict[str, Any]]] = UNSET
    argocd: Optional[dict[str, Any]] = UNSET
    argocd_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdConfigmap")
    argocd_known_hosts_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdKnownHostsConfigmap")
    argocd_rbac_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdRbacConfigmap")
    argocd_tls_certs_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="argocdTlsCertsConfigmap")
    clusters: Optional[list[dict[str, Any]]] = UNSET
    config_management_plugins: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="configManagementPlugins")
    image_updater_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="imageUpdaterConfigmap")
    image_updater_ssh_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="imageUpdaterSshConfigmap")
    notifications_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="notificationsConfigmap")


class AkuityArgocdV1ExportInstanceResponseDict(TypedDict):
    app_projects: NotRequired[list[dict[str, Any]]]
    application_sets: NotRequired[list[dict[str, Any]]]
    applications: NotRequired[list[dict[str, Any]]]
    argocd: NotRequired[dict[str, Any]]
    argocd_configmap: NotRequired[dict[str, Any]]
    argocd_known_hosts_configmap: NotRequired[dict[str, Any]]
    argocd_rbac_configmap: NotRequired[dict[str, Any]]
    argocd_tls_certs_configmap: NotRequired[dict[str, Any]]
    clusters: NotRequired[list[dict[str, Any]]]
    config_management_plugins: NotRequired[list[dict[str, Any]]]
    image_updater_configmap: NotRequired[dict[str, Any]]
    image_updater_ssh_configmap: NotRequired[dict[str, Any]]
    notifications_configmap: NotRequired[dict[str, Any]]
