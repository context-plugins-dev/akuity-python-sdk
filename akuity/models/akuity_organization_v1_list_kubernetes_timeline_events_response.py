from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_timeline_event import (
    AkuityOrganizationV1TimelineEvent,
    AkuityOrganizationV1TimelineEventDict,
)


class AkuityOrganizationV1ListKubernetesTimelineEventsResponse(SdkBaseModel):
    events: Optional[list[AkuityOrganizationV1TimelineEvent]] = UNSET


class AkuityOrganizationV1ListKubernetesTimelineEventsResponseDict(TypedDict):
    events: NotRequired[list[AkuityOrganizationV1TimelineEventDict]]
