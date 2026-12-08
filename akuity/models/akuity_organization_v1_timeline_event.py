from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.akuity_organization_v1_timeline_event_severity import AkuityOrganizationV1TimelineEventSeverityOrStr
from .enums.akuity_organization_v1_timeline_event_type import AkuityOrganizationV1TimelineEventTypeOrStr


class AkuityOrganizationV1TimelineEvent(SdkBaseModel):
    argocd_application_link: Optional[str] = Field(default=UNSET, alias="argocdApplicationLink")
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    count: Optional[int] = UNSET
    event_type: Optional[AkuityOrganizationV1TimelineEventTypeOrStr] = Field(default=UNSET, alias="eventType")
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    last_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastTimestamp")
    message: Optional[str] = UNSET
    new_value: Optional[str] = Field(default=UNSET, alias="newValue")
    old_value: Optional[str] = Field(default=UNSET, alias="oldValue")
    reason: Optional[str] = UNSET
    severity: Optional[AkuityOrganizationV1TimelineEventSeverityOrStr] = UNSET
    timeline_resource_id: Optional[str] = Field(default=UNSET, alias="timelineResourceId")
    timestamp: Optional[RFC3339DateTime] = UNSET


class AkuityOrganizationV1TimelineEventDict(TypedDict):
    argocd_application_link: NotRequired[str]
    cluster_id: NotRequired[str]
    count: NotRequired[int]
    event_type: NotRequired[AkuityOrganizationV1TimelineEventTypeOrStr]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    last_timestamp: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
    new_value: NotRequired[str]
    old_value: NotRequired[str]
    reason: NotRequired[str]
    severity: NotRequired[AkuityOrganizationV1TimelineEventSeverityOrStr]
    timeline_resource_id: NotRequired[str]
    timestamp: NotRequired[RFC3339DateTime]
