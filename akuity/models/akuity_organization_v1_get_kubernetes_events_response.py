from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_kubernetes_events_data import (
    AkuityOrganizationV1KubernetesEventsData,
    AkuityOrganizationV1KubernetesEventsDataDict,
)


class AkuityOrganizationV1GetKubernetesEventsResponse(SdkBaseModel):
    events: Optional[list[AkuityOrganizationV1KubernetesEventsData]] = UNSET


class AkuityOrganizationV1GetKubernetesEventsResponseDict(TypedDict):
    events: NotRequired[list[AkuityOrganizationV1KubernetesEventsDataDict]]
