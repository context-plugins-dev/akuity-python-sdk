from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_timeline_resource import (
    AkuityOrganizationV1TimelineResource,
    AkuityOrganizationV1TimelineResourceDict,
)


class AkuityOrganizationV1ListKubernetesTimelineResourcesResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    resources: Optional[list[AkuityOrganizationV1TimelineResource]] = UNSET


class AkuityOrganizationV1ListKubernetesTimelineResourcesResponseDict(TypedDict):
    count: NotRequired[int]
    resources: NotRequired[list[AkuityOrganizationV1TimelineResourceDict]]
