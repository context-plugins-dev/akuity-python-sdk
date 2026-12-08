from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_instance_quota_summary import (
    AkuityOrganizationV1InstanceQuotaSummary,
    AkuityOrganizationV1InstanceQuotaSummaryDict,
)


class AkuityOrganizationV1InstanceQuota(SdkBaseModel):
    current_apps_count: Optional[int] = Field(default=UNSET, alias="currentAppsCount")
    instance: Optional[AkuityOrganizationV1InstanceQuotaSummary] = UNSET
    max_apps_count: Optional[int] = Field(default=UNSET, alias="maxAppsCount")


class AkuityOrganizationV1InstanceQuotaDict(TypedDict):
    current_apps_count: NotRequired[int]
    instance: NotRequired[AkuityOrganizationV1InstanceQuotaSummaryDict]
    max_apps_count: NotRequired[int]
