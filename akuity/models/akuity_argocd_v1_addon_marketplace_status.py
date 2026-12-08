from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_event import AkuityArgocdV1AddonEvent, AkuityArgocdV1AddonEventDict


class AkuityArgocdV1AddonMarketplaceStatus(SdkBaseModel):
    event_list: Optional[list[AkuityArgocdV1AddonEvent]] = Field(default=UNSET, alias="eventList")
    last_processed_hash: Optional[str] = Field(default=UNSET, alias="lastProcessedHash")
    processing: Optional[bool] = UNSET


class AkuityArgocdV1AddonMarketplaceStatusDict(TypedDict):
    event_list: NotRequired[list[AkuityArgocdV1AddonEventDict]]
    last_processed_hash: NotRequired[str]
    processing: NotRequired[bool]
