from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_health_status import AkuityOrganizationV1HealthStatusOrStr
from .enums.akuity_organization_v1_sync_status import AkuityOrganizationV1SyncStatusOrStr


class AkuityOrganizationV1ArgoCdApplication(SdkBaseModel):
    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    groups: Optional[list[str]] = UNSET
    health_status: Optional[AkuityOrganizationV1HealthStatusOrStr] = Field(default=UNSET, alias="healthStatus")
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    link: Optional[str] = UNSET
    name: Optional[str] = UNSET
    namespace: Optional[str] = UNSET
    sync_status: Optional[AkuityOrganizationV1SyncStatusOrStr] = Field(default=UNSET, alias="syncStatus")


class AkuityOrganizationV1ArgoCdApplicationDict(TypedDict):
    cluster_name: NotRequired[str]
    groups: NotRequired[list[str]]
    health_status: NotRequired[AkuityOrganizationV1HealthStatusOrStr]
    instance_id: NotRequired[str]
    instance_name: NotRequired[str]
    link: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    sync_status: NotRequired[AkuityOrganizationV1SyncStatusOrStr]
