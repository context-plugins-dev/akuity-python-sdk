from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install import (
    AkuityArgocdV1AddonMarketplaceInstall,
    AkuityArgocdV1AddonMarketplaceInstallDict,
)
from .enums.akuity_types_events_v1_event_type import AkuityTypesEventsV1EventTypeOrStr


class AkuityArgocdV1WatchAddonMarketplaceInstallsResponse(SdkBaseModel):
    item: Optional[AkuityArgocdV1AddonMarketplaceInstall] = UNSET
    type_: Optional[AkuityTypesEventsV1EventTypeOrStr] = Field(default=UNSET, alias="type")


class AkuityArgocdV1WatchAddonMarketplaceInstallsResponseDict(TypedDict):
    item: NotRequired[AkuityArgocdV1AddonMarketplaceInstallDict]
    type_: NotRequired[AkuityTypesEventsV1EventTypeOrStr]
