from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UpdateArgocdInstancesQuotaRequest(SdkBaseModel):
    instance_quota: Optional[dict[str, int]] = Field(default=UNSET, alias="instanceQuota")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1UpdateArgocdInstancesQuotaRequestDict(TypedDict):
    instance_quota: NotRequired[dict[str, int]]
    organization_id: NotRequired[str]
