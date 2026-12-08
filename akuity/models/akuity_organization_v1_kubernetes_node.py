from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1KubernetesNode(SdkBaseModel):
    allocated_pods: Optional[str] = Field(default=UNSET, alias="allocatedPods")
    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    cri: Optional[str] = UNSET
    fill_value: Optional[float] = Field(default=UNSET, alias="fillValue")
    groups: Optional[list[str]] = UNSET
    hostname: Optional[str] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    kubelet_version: Optional[str] = Field(default=UNSET, alias="kubeletVersion")
    name: Optional[str] = UNSET
    platform: Optional[str] = UNSET
    region: Optional[str] = UNSET
    usage_cpu: Optional[float] = Field(default=UNSET, alias="usageCpu")
    usage_memory: Optional[float] = Field(default=UNSET, alias="usageMemory")


class AkuityOrganizationV1KubernetesNodeDict(TypedDict):
    allocated_pods: NotRequired[str]
    availability_zone: NotRequired[str]
    cluster_name: NotRequired[str]
    cri: NotRequired[str]
    fill_value: NotRequired[float]
    groups: NotRequired[list[str]]
    hostname: NotRequired[str]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_name: NotRequired[str]
    kubelet_version: NotRequired[str]
    name: NotRequired[str]
    platform: NotRequired[str]
    region: NotRequired[str]
    usage_cpu: NotRequired[float]
    usage_memory: NotRequired[float]
