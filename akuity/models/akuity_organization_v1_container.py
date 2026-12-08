from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_container_status import AkuityOrganizationV1ContainerStatusOrStr
from .enums.akuity_organization_v1_container_type import AkuityOrganizationV1ContainerTypeOrStr


class AkuityOrganizationV1Container(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    cpu_limit: Optional[float] = Field(default=UNSET, alias="cpuLimit")
    cpu_request: Optional[float] = Field(default=UNSET, alias="cpuRequest")
    cpu_usage: Optional[float] = Field(default=UNSET, alias="cpuUsage")
    id: Optional[str] = UNSET
    image: Optional[str] = UNSET
    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    image_tag: Optional[str] = Field(default=UNSET, alias="imageTag")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    memory_limit: Optional[float] = Field(default=UNSET, alias="memoryLimit")
    memory_request: Optional[float] = Field(default=UNSET, alias="memoryRequest")
    memory_usage: Optional[float] = Field(default=UNSET, alias="memoryUsage")
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    node_name: Optional[str] = Field(default=UNSET, alias="nodeName")
    pod_id: Optional[str] = Field(default=UNSET, alias="podId")
    pod_name: Optional[str] = Field(default=UNSET, alias="podName")
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    status: Optional[AkuityOrganizationV1ContainerStatusOrStr] = UNSET
    type_: Optional[AkuityOrganizationV1ContainerTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityOrganizationV1ContainerDict(TypedDict):
    cluster_id: NotRequired[str]
    cpu_limit: NotRequired[float]
    cpu_request: NotRequired[float]
    cpu_usage: NotRequired[float]
    id: NotRequired[str]
    image: NotRequired[str]
    image_digest: NotRequired[str]
    image_tag: NotRequired[str]
    instance_id: NotRequired[str]
    memory_limit: NotRequired[float]
    memory_request: NotRequired[float]
    memory_usage: NotRequired[float]
    name: NotRequired[str]
    namespace: NotRequired[str]
    node_name: NotRequired[str]
    pod_id: NotRequired[str]
    pod_name: NotRequired[str]
    start_time: NotRequired[str]
    status: NotRequired[AkuityOrganizationV1ContainerStatusOrStr]
    type_: NotRequired[AkuityOrganizationV1ContainerTypeOrStr]
