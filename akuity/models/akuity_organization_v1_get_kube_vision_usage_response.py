from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kube_vision_usage import (
    AkuityOrganizationV1KubeVisionUsage,
    AkuityOrganizationV1KubeVisionUsageDict,
)


class AkuityOrganizationV1GetKubeVisionUsageResponse(SdkBaseModel):
    usage: Optional[list[AkuityOrganizationV1KubeVisionUsage]] = UNSET


class AkuityOrganizationV1GetKubeVisionUsageResponseDict(TypedDict):
    usage: NotRequired[list[AkuityOrganizationV1KubeVisionUsageDict]]
