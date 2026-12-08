from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1NamespaceDetail(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    fill_value: Optional[float] = Field(default=UNSET, alias="fillValue")
    groups: Optional[list[str]] = UNSET
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    name: Optional[str] = UNSET
    pod_count: Optional[int] = Field(default=UNSET, alias="podCount")
    request_cpu: Optional[float] = Field(default=UNSET, alias="requestCpu")
    request_memory: Optional[float] = Field(default=UNSET, alias="requestMemory")
    running_pod_count: Optional[int] = Field(default=UNSET, alias="runningPodCount")
    usage_cpu: Optional[float] = Field(default=UNSET, alias="usageCpu")
    usage_memory: Optional[float] = Field(default=UNSET, alias="usageMemory")


class AkuityOrganizationV1NamespaceDetailDict(TypedDict):
    cluster_id: NotRequired[str]
    fill_value: NotRequired[float]
    groups: NotRequired[list[str]]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    name: NotRequired[str]
    pod_count: NotRequired[int]
    request_cpu: NotRequired[float]
    request_memory: NotRequired[float]
    running_pod_count: NotRequired[int]
    usage_cpu: NotRequired[float]
    usage_memory: NotRequired[float]
