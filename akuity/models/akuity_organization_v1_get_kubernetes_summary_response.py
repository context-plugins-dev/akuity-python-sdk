from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_scheduled_task_overview import (
    AkuityOrganizationV1ScheduledTaskOverview,
    AkuityOrganizationV1ScheduledTaskOverviewDict,
)


class AkuityOrganizationV1GetKubernetesSummaryResponse(SdkBaseModel):
    api_resource_count: Optional[int] = Field(default=UNSET, alias="apiResourceCount")
    cluster_count: Optional[int] = Field(default=UNSET, alias="clusterCount")
    container_count: Optional[int] = Field(default=UNSET, alias="containerCount")
    cve_count: Optional[int] = Field(default=UNSET, alias="cveCount")
    deprecated_api_count: Optional[int] = Field(default=UNSET, alias="deprecatedApiCount")
    image_count: Optional[int] = Field(default=UNSET, alias="imageCount")
    incident_count: Optional[int] = Field(default=UNSET, alias="incidentCount")
    instance_count: Optional[int] = Field(default=UNSET, alias="instanceCount")
    node_count: Optional[int] = Field(default=UNSET, alias="nodeCount")
    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")
    pod_count: Optional[int] = Field(default=UNSET, alias="podCount")
    scheduled_task_overview: Optional[AkuityOrganizationV1ScheduledTaskOverview] = Field(
        default=UNSET, alias="scheduledTaskOverview"
    )
    stuck_in_deletion_count: Optional[int] = Field(default=UNSET, alias="stuckInDeletionCount")


class AkuityOrganizationV1GetKubernetesSummaryResponseDict(TypedDict):
    api_resource_count: NotRequired[int]
    cluster_count: NotRequired[int]
    container_count: NotRequired[int]
    cve_count: NotRequired[int]
    deprecated_api_count: NotRequired[int]
    image_count: NotRequired[int]
    incident_count: NotRequired[int]
    instance_count: NotRequired[int]
    node_count: NotRequired[int]
    object_count: NotRequired[int]
    pod_count: NotRequired[int]
    scheduled_task_overview: NotRequired[AkuityOrganizationV1ScheduledTaskOverviewDict]
    stuck_in_deletion_count: NotRequired[int]
