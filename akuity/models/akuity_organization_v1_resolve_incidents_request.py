from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_incident_status import AkuityOrganizationV1IncidentStatusOrStr


class AkuityOrganizationV1ResolveIncidentsRequest(SdkBaseModel):
    application: Optional[str] = UNSET
    apply_to_all: Optional[bool] = Field(default=UNSET, alias="applyToAll")
    cluster_id: Optional[str] = Field(default=UNSET, alias="clusterId")
    incident_ids: Optional[list[str]] = Field(default=UNSET, alias="incidentIds")
    incident_status: Optional[AkuityOrganizationV1IncidentStatusOrStr] = Field(default=UNSET, alias="incidentStatus")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    kargo_instance_id: Optional[str] = Field(default=UNSET, alias="kargoInstanceId")
    kargo_project: Optional[str] = Field(default=UNSET, alias="kargoProject")
    namespace: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    resolved: Optional[bool] = UNSET
    title_contains: Optional[str] = Field(default=UNSET, alias="titleContains")


class AkuityOrganizationV1ResolveIncidentsRequestDict(TypedDict):
    application: NotRequired[str]
    apply_to_all: NotRequired[bool]
    cluster_id: NotRequired[str]
    incident_ids: NotRequired[list[str]]
    incident_status: NotRequired[AkuityOrganizationV1IncidentStatusOrStr]
    instance_id: NotRequired[str]
    kargo_instance_id: NotRequired[str]
    kargo_project: NotRequired[str]
    namespace: NotRequired[str]
    organization_id: NotRequired[str]
    resolved: NotRequired[bool]
    title_contains: NotRequired[str]
