from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kargo_instance_quota import (
    AkuityOrganizationV1KargoInstanceQuota,
    AkuityOrganizationV1KargoInstanceQuotaDict,
)


class AkuityOrganizationV1ListKargoInstancesQuotaResponse(SdkBaseModel):
    instances: Optional[list[AkuityOrganizationV1KargoInstanceQuota]] = UNSET


class AkuityOrganizationV1ListKargoInstancesQuotaResponseDict(TypedDict):
    instances: NotRequired[list[AkuityOrganizationV1KargoInstanceQuotaDict]]
