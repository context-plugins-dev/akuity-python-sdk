from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_pod_detail import (
    AkuityOrganizationV1KubernetesPodDetail,
    AkuityOrganizationV1KubernetesPodDetailDict,
)


class AkuityOrganizationV1GetKubernetesPodResponse(SdkBaseModel):
    pod: Optional[AkuityOrganizationV1KubernetesPodDetail] = UNSET


class AkuityOrganizationV1GetKubernetesPodResponseDict(TypedDict):
    pod: NotRequired[AkuityOrganizationV1KubernetesPodDetailDict]
