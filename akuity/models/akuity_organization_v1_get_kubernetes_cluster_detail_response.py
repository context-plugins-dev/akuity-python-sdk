from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1GetKubernetesClusterDetailResponse(SdkBaseModel):
    cpu_allocatable: Optional[float] = Field(default=UNSET, alias="cpuAllocatable")
    cpu_request: Optional[float] = Field(default=UNSET, alias="cpuRequest")
    cpu_usage: Optional[float] = Field(default=UNSET, alias="cpuUsage")
    id: Optional[str] = UNSET
    memory_allocatable: Optional[float] = Field(default=UNSET, alias="memoryAllocatable")
    memory_request: Optional[float] = Field(default=UNSET, alias="memoryRequest")
    memory_usage: Optional[float] = Field(default=UNSET, alias="memoryUsage")
    name: Optional[str] = UNSET
    node_count: Optional[int] = Field(default=UNSET, alias="nodeCount")
    pod_allocatable: Optional[int] = Field(default=UNSET, alias="podAllocatable")
    pod_running: Optional[int] = Field(default=UNSET, alias="podRunning")
    pod_total: Optional[int] = Field(default=UNSET, alias="podTotal")


class AkuityOrganizationV1GetKubernetesClusterDetailResponseDict(TypedDict):
    cpu_allocatable: NotRequired[float]
    cpu_request: NotRequired[float]
    cpu_usage: NotRequired[float]
    id: NotRequired[str]
    memory_allocatable: NotRequired[float]
    memory_request: NotRequired[float]
    memory_usage: NotRequired[float]
    name: NotRequired[str]
    node_count: NotRequired[int]
    pod_allocatable: NotRequired[int]
    pod_running: NotRequired[int]
    pod_total: NotRequired[int]
