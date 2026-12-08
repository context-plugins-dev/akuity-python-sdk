from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_instance_quota import (
    AkuityOrganizationV1InstanceQuota,
    AkuityOrganizationV1InstanceQuotaDict,
)


class AkuityOrganizationV1ListArgocdInstancesQuotaResponse(SdkBaseModel):
    instances: Optional[list[AkuityOrganizationV1InstanceQuota]] = UNSET


class AkuityOrganizationV1ListArgocdInstancesQuotaResponseDict(TypedDict):
    instances: NotRequired[list[AkuityOrganizationV1InstanceQuotaDict]]
