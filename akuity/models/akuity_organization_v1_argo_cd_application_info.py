from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_health_status import AkuityOrganizationV1HealthStatusOrStr
from .enums.akuity_organization_v1_sync_status import AkuityOrganizationV1SyncStatusOrStr


class AkuityOrganizationV1ArgoCdApplicationInfo(SdkBaseModel):
    health_status: Optional[AkuityOrganizationV1HealthStatusOrStr] = Field(default=UNSET, alias="healthStatus")
    link: Optional[str] = UNSET
    name: Optional[str] = UNSET
    sync_status: Optional[AkuityOrganizationV1SyncStatusOrStr] = Field(default=UNSET, alias="syncStatus")


class AkuityOrganizationV1ArgoCdApplicationInfoDict(TypedDict):
    health_status: NotRequired[AkuityOrganizationV1HealthStatusOrStr]
    link: NotRequired[str]
    name: NotRequired[str]
    sync_status: NotRequired[AkuityOrganizationV1SyncStatusOrStr]
