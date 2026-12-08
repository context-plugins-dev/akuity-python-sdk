from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_instance import AkuityArgocdV1Instance, AkuityArgocdV1InstanceDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityArgocdV1WatchInstancesResponse(SdkBaseModel):
    item: Optional[AkuityArgocdV1Instance] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1WatchInstancesResponseDict(TypedDict):
    item: NotRequired[AkuityArgocdV1InstanceDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
