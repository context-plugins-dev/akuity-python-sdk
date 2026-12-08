from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_resource_diff_item import (
    AkuityOrganizationV1KubernetesResourceDiffItem,
    AkuityOrganizationV1KubernetesResourceDiffItemDict,
)


class AkuityOrganizationV1GetKubernetesResourceDiffResponse(SdkBaseModel):
    items: Optional[list[AkuityOrganizationV1KubernetesResourceDiffItem]] = UNSET


class AkuityOrganizationV1GetKubernetesResourceDiffResponseDict(TypedDict):
    items: NotRequired[list[AkuityOrganizationV1KubernetesResourceDiffItemDict]]
