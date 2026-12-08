from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_repo import AkuityArgocdV1AddonRepo, AkuityArgocdV1AddonRepoDict
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityArgocdV1WatchInstanceAddonReposResponse(SdkBaseModel):
    item: Optional[AkuityArgocdV1AddonRepo] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1WatchInstanceAddonReposResponseDict(TypedDict):
    item: NotRequired[AkuityArgocdV1AddonRepoDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
