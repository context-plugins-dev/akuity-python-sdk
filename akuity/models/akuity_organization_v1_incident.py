from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AkuityOrganizationV1Incident(SdkBaseModel):
    application: Optional[str] = UNSET
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    incident_number: Optional[int] = Field(default=UNSET, alias="incidentNumber")
    instance_hostname: Optional[str] = Field(default=UNSET, alias="instanceHostname")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    namespace: Optional[str] = UNSET
    resolution: Optional[str] = UNSET
    resolved_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="resolvedAt")
    root_cause: Optional[str] = Field(default=UNSET, alias="rootCause")
    summary: Optional[str] = UNSET


class AkuityOrganizationV1IncidentDict(TypedDict):
    application: NotRequired[str]
    cluster_id: NotRequired[str]
    incident_number: NotRequired[int]
    instance_hostname: NotRequired[str]
    instance_id: NotRequired[str]
    namespace: NotRequired[str]
    resolution: NotRequired[str]
    resolved_at: NotRequired[RFC3339DateTime]
    root_cause: NotRequired[str]
    summary: NotRequired[str]
