from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_ai_usage import AkuityOrganizationV1AiUsage, AkuityOrganizationV1AiUsageDict


class AkuityOrganizationV1KubeVisionUsage(SdkBaseModel):
    ai_usage: Optional[AkuityOrganizationV1AiUsage] = Field(default=UNSET, alias="aiUsage")
    api_resource_count: Optional[int] = Field(default=UNSET, alias="apiResourceCount")
    application_count: Optional[int] = Field(default=UNSET, alias="applicationCount")
    cluster_count: Optional[int] = Field(default=UNSET, alias="clusterCount")
    container_count: Optional[int] = Field(default=UNSET, alias="containerCount")
    instance_count: Optional[int] = Field(default=UNSET, alias="instanceCount")
    node_count: Optional[int] = Field(default=UNSET, alias="nodeCount")
    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")
    pod_count: Optional[int] = Field(default=UNSET, alias="podCount")
    timestamp: Optional[RFC3339DateTime] = UNSET


class AkuityOrganizationV1KubeVisionUsageDict(TypedDict):
    ai_usage: NotRequired[AkuityOrganizationV1AiUsageDict]
    api_resource_count: NotRequired[int]
    application_count: NotRequired[int]
    cluster_count: NotRequired[int]
    container_count: NotRequired[int]
    instance_count: NotRequired[int]
    node_count: NotRequired[int]
    object_count: NotRequired[int]
    pod_count: NotRequired[int]
    timestamp: NotRequired[RFC3339DateTime]
