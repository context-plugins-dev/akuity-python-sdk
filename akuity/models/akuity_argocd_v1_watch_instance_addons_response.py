from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon import AkuityArgocdV1Addon, AkuityArgocdV1AddonDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityArgocdV1WatchInstanceAddonsResponse(SdkBaseModel):
    item: Optional[AkuityArgocdV1Addon] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1WatchInstanceAddonsResponseDict(TypedDict):
    item: NotRequired[AkuityArgocdV1AddonDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
