from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_agent_state import AkuityArgocdV1AgentState, AkuityArgocdV1AgentStateDict
from .akuity_argocd_v1_cluster_data import AkuityArgocdV1ClusterData, AkuityArgocdV1ClusterDataDict
from .akuity_argocd_v1_cluster_kubernetes_status import (
    AkuityArgocdV1ClusterKubernetesStatus,
    AkuityArgocdV1ClusterKubernetesStatusDict,
)
from .akuity_types_status_health_v1_status import AkuityTypesStatusHealthV1Status, AkuityTypesStatusHealthV1StatusDict
from .akuity_types_status_reconciliation_v1_status import (
    AkuityTypesStatusReconciliationV1Status,
    AkuityTypesStatusReconciliationV1StatusDict,
)


class AkuityArgocdV1Cluster(SdkBaseModel):
    agent_state: Optional[AkuityArgocdV1AgentState] = Field(default=UNSET, alias="agentState")
    credential_rotation_allowed: Optional[bool] = Field(default=UNSET, alias="credentialRotationAllowed")
    data: Optional[AkuityArgocdV1ClusterData] = UNSET
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    description: Optional[str] = UNSET
    health_status: Optional[AkuityTypesStatusHealthV1Status] = Field(default=UNSET, alias="healthStatus")
    id: Optional[str] = UNSET
    k8s_status: Optional[AkuityArgocdV1ClusterKubernetesStatus] = Field(default=UNSET, alias="k8sStatus")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    namespace_scoped: Optional[bool] = Field(default=UNSET, alias="namespaceScoped")
    observed_generation: Optional[str] = Field(default=UNSET, alias="observedGeneration")
    readonly_settings_changed_generation: Optional[str] = Field(
        default=UNSET, alias="readonlySettingsChangedGeneration"
    )
    reconciliation_status: Optional[AkuityTypesStatusReconciliationV1Status] = Field(
        default=UNSET, alias="reconciliationStatus"
    )
    support_access_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="supportAccessUntil")


class AkuityArgocdV1ClusterDict(TypedDict):
    agent_state: NotRequired[AkuityArgocdV1AgentStateDict]
    credential_rotation_allowed: NotRequired[bool]
    data: NotRequired[AkuityArgocdV1ClusterDataDict]
    delete_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    health_status: NotRequired[AkuityTypesStatusHealthV1StatusDict]
    id: NotRequired[str]
    k8s_status: NotRequired[AkuityArgocdV1ClusterKubernetesStatusDict]
    name: NotRequired[str]
    namespace: NotRequired[str]
    namespace_scoped: NotRequired[bool]
    observed_generation: NotRequired[str]
    readonly_settings_changed_generation: NotRequired[str]
    reconciliation_status: NotRequired[AkuityTypesStatusReconciliationV1StatusDict]
    support_access_until: NotRequired[RFC3339DateTime]
