from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_kubernetes_pod_status import AkuityOrganizationV1KubernetesPodStatusOrStr


class AkuityOrganizationV1KubernetesPodDetail(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    node_name: Optional[str] = Field(default=UNSET, alias="nodeName")
    region: Optional[str] = UNSET
    status: Optional[AkuityOrganizationV1KubernetesPodStatusOrStr] = UNSET
    usage_cpu: Optional[float] = Field(default=UNSET, alias="usageCpu")
    usage_memory: Optional[float] = Field(default=UNSET, alias="usageMemory")


class AkuityOrganizationV1KubernetesPodDetailDict(TypedDict):
    availability_zone: NotRequired[str]
    cluster_name: NotRequired[str]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_name: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    node_name: NotRequired[str]
    region: NotRequired[str]
    status: NotRequired[AkuityOrganizationV1KubernetesPodStatusOrStr]
    usage_cpu: NotRequired[float]
    usage_memory: NotRequired[float]
