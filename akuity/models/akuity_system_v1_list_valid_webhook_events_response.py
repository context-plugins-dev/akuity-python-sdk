from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_event_filters import AkuitySystemV1EventFilters, AkuitySystemV1EventFiltersDict


class AkuitySystemV1ListValidWebhookEventsResponse(SdkBaseModel):
    events: Optional[dict[str, AkuitySystemV1EventFilters]] = UNSET


class AkuitySystemV1ListValidWebhookEventsResponseDict(TypedDict):
    events: NotRequired[dict[str, AkuitySystemV1EventFiltersDict]]
