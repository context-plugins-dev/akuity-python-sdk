from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_argo_cd_config_map import AkuityArgocdV1ArgoCdConfigMap, AkuityArgocdV1ArgoCdConfigMapDict
from .akuity_argocd_v1_argo_cdrbac_config_map import (
    AkuityArgocdV1ArgoCdrbacConfigMap,
    AkuityArgocdV1ArgoCdrbacConfigMapDict,
)
from .akuity_argocd_v1_instance_info import AkuityArgocdV1InstanceInfo, AkuityArgocdV1InstanceInfoDict
from .akuity_argocd_v1_instance_spec import AkuityArgocdV1InstanceSpec, AkuityArgocdV1InstanceSpecDict
from .akuity_types_status_health_v1_status import AkuityTypesStatusHealthV1Status, AkuityTypesStatusHealthV1StatusDict
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityArgocdV1Instance(SdkBaseModel):
    cluster_count: Optional[int] = Field(default=UNSET, alias="clusterCount")
    config: Optional[AkuityArgocdV1ArgoCdConfigMap] = UNSET
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    description: Optional[str] = UNSET
    generation: Optional[int] = UNSET
    health_status: Optional[AkuityTypesStatusHealthV1Status] = Field(default=UNSET, alias="healthStatus")
    hostname: Optional[str] = UNSET
    id: Optional[str] = UNSET
    info: Optional[AkuityArgocdV1InstanceInfo] = UNSET
    name: Optional[str] = UNSET
    not_integration_cluster_count: Optional[int] = Field(default=UNSET, alias="notIntegrationClusterCount")
    owner_organization_name: Optional[str] = Field(default=UNSET, alias="ownerOrganizationName")
    rbac_config: Optional[AkuityArgocdV1ArgoCdrbacConfigMap] = Field(default=UNSET, alias="rbacConfig")
    recent_processed_event_id: Optional[int] = Field(default=UNSET, alias="recentProcessedEventId")
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )
    secrets: Optional[dict[str, str]] = UNSET
    shard: Optional[str] = UNSET
    spec: Optional[AkuityArgocdV1InstanceSpec] = UNSET
    unsupported_version: Optional[bool] = Field(default=UNSET, alias="unsupportedVersion")
    version: Optional[str] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1InstanceDict(TypedDict):
    cluster_count: NotRequired[int]
    config: NotRequired[AkuityArgocdV1ArgoCdConfigMapDict]
    delete_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    generation: NotRequired[int]
    health_status: NotRequired[AkuityTypesStatusHealthV1StatusDict]
    hostname: NotRequired[str]
    id: NotRequired[str]
    info: NotRequired[AkuityArgocdV1InstanceInfoDict]
    name: NotRequired[str]
    not_integration_cluster_count: NotRequired[int]
    owner_organization_name: NotRequired[str]
    rbac_config: NotRequired[AkuityArgocdV1ArgoCdrbacConfigMapDict]
    recent_processed_event_id: NotRequired[int]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
    secrets: NotRequired[dict[str, str]]
    shard: NotRequired[str]
    spec: NotRequired[AkuityArgocdV1InstanceSpecDict]
    unsupported_version: NotRequired[bool]
    version: NotRequired[str]
    workspace_id: NotRequired[str]
