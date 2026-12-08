from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_instance import AkuityKargoV1KargoInstance, AkuityKargoV1KargoInstanceDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityKargoV1WatchKargoInstancesResponse(SdkBaseModel):
    item: Optional[AkuityKargoV1KargoInstance] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityKargoV1WatchKargoInstancesResponseDict(TypedDict):
    item: NotRequired[AkuityKargoV1KargoInstanceDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
