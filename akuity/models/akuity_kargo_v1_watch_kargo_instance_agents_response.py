from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_agent import AkuityKargoV1KargoAgent, AkuityKargoV1KargoAgentDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityKargoV1WatchKargoInstanceAgentsResponse(SdkBaseModel):
    item: Optional[AkuityKargoV1KargoAgent] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityKargoV1WatchKargoInstanceAgentsResponseDict(TypedDict):
    item: NotRequired[AkuityKargoV1KargoAgentDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
