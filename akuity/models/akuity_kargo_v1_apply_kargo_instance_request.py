from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_kargo_v1_prune_resource_type import AkuityKargoV1PruneResourceTypeOrStr
from .enums.akuity_types_id_v1_type import AkuityTypesIdV1TypeOrStr


class AkuityKargoV1ApplyKargoInstanceRequest(SdkBaseModel):
    agents: Optional[list[dict[str, Any]]] = UNSET
    analysis_templates: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="analysisTemplates")
    cluster_message_channels: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="clusterMessageChannels")
    cluster_promotion_tasks: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="clusterPromotionTasks")
    configmaps: Optional[list[dict[str, Any]]] = UNSET
    event_routers: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="eventRouters")
    id: Optional[str] = UNSET
    id_type: Optional[AkuityTypesIdV1TypeOrStr] = Field(default=UNSET, alias="idType")
    kargo: Optional[dict[str, Any]] = UNSET
    kargo_configmap: Optional[dict[str, Any]] = Field(default=UNSET, alias="kargoConfigmap")
    kargo_secret: Optional[dict[str, Any]] = Field(default=UNSET, alias="kargoSecret")
    message_channels: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="messageChannels")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    project_configs: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="projectConfigs")
    projects: Optional[list[dict[str, Any]]] = UNSET
    promotion_tasks: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="promotionTasks")
    prune_resource_types: Optional[list[AkuityKargoV1PruneResourceTypeOrStr]] = Field(
        default=UNSET, alias="pruneResourceTypes"
    )
    repo_credentials: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="repoCredentials")
    role_bindings: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="roleBindings")
    roles: Optional[list[dict[str, Any]]] = UNSET
    service_accounts: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="serviceAccounts")
    stages: Optional[list[dict[str, Any]]] = UNSET
    warehouses: Optional[list[dict[str, Any]]] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1ApplyKargoInstanceRequestDict(TypedDict):
    agents: NotRequired[list[dict[str, Any]]]
    analysis_templates: NotRequired[list[dict[str, Any]]]
    cluster_message_channels: NotRequired[list[dict[str, Any]]]
    cluster_promotion_tasks: NotRequired[list[dict[str, Any]]]
    configmaps: NotRequired[list[dict[str, Any]]]
    event_routers: NotRequired[list[dict[str, Any]]]
    id: NotRequired[str]
    id_type: NotRequired[AkuityTypesIdV1TypeOrStr]
    kargo: NotRequired[dict[str, Any]]
    kargo_configmap: NotRequired[dict[str, Any]]
    kargo_secret: NotRequired[dict[str, Any]]
    message_channels: NotRequired[list[dict[str, Any]]]
    organization_id: NotRequired[str]
    project_configs: NotRequired[list[dict[str, Any]]]
    projects: NotRequired[list[dict[str, Any]]]
    promotion_tasks: NotRequired[list[dict[str, Any]]]
    prune_resource_types: NotRequired[list[AkuityKargoV1PruneResourceTypeOrStr]]
    repo_credentials: NotRequired[list[dict[str, Any]]]
    role_bindings: NotRequired[list[dict[str, Any]]]
    roles: NotRequired[list[dict[str, Any]]]
    service_accounts: NotRequired[list[dict[str, Any]]]
    stages: NotRequired[list[dict[str, Any]]]
    warehouses: NotRequired[list[dict[str, Any]]]
    workspace_id: NotRequired[str]
