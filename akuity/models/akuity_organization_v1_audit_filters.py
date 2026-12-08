from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_object_filter import AkuityOrganizationV1ObjectFilter, AkuityOrganizationV1ObjectFilterDict


class AkuityOrganizationV1AuditFilters(SdkBaseModel):
    action: Optional[list[str]] = UNSET
    actor_id: Optional[list[str]] = Field(default=UNSET, alias="actorId")
    actor_type: Optional[list[str]] = Field(default=UNSET, alias="actorType")
    addon_marketplace_install: Optional[AkuityOrganizationV1ObjectFilter] = Field(
        default=UNSET, alias="addonMarketplaceInstall"
    )
    addon_repos: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="addonRepos")
    addons: Optional[AkuityOrganizationV1ObjectFilter] = UNSET
    api_keys: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="apiKeys")
    argocd_application: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="argocdApplication")
    argocd_cluster: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="argocdCluster")
    argocd_instance: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="argocdInstance")
    argocd_project: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="argocdProject")
    custom_roles: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="customRoles")
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    k8s_resource: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="k8sResource")
    kargo_agent: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="kargoAgent")
    kargo_freight: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="kargoFreight")
    kargo_instance: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="kargoInstance")
    kargo_promotion: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="kargoPromotion")
    limit: Optional[int] = UNSET
    member: Optional[AkuityOrganizationV1ObjectFilter] = UNSET
    notification_cfg: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="notificationCfg")
    offset: Optional[int] = UNSET
    organization: Optional[AkuityOrganizationV1ObjectFilter] = UNSET
    organization_invite: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="organizationInvite")
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    workspace: Optional[AkuityOrganizationV1ObjectFilter] = UNSET
    workspace_member: Optional[AkuityOrganizationV1ObjectFilter] = Field(default=UNSET, alias="workspaceMember")


class AkuityOrganizationV1AuditFiltersDict(TypedDict):
    action: NotRequired[list[str]]
    actor_id: NotRequired[list[str]]
    actor_type: NotRequired[list[str]]
    addon_marketplace_install: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    addon_repos: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    addons: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    api_keys: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    argocd_application: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    argocd_cluster: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    argocd_instance: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    argocd_project: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    custom_roles: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    end_time: NotRequired[str]
    k8s_resource: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    kargo_agent: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    kargo_freight: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    kargo_instance: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    kargo_promotion: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    limit: NotRequired[int]
    member: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    notification_cfg: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    offset: NotRequired[int]
    organization: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    organization_invite: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    start_time: NotRequired[str]
    workspace: NotRequired[AkuityOrganizationV1ObjectFilterDict]
    workspace_member: NotRequired[AkuityOrganizationV1ObjectFilterDict]
