from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_applications_health import AkuityArgocdV1ApplicationsHealth, AkuityArgocdV1ApplicationsHealthDict
from .akuity_argocd_v1_applications_sync_status import (
    AkuityArgocdV1ApplicationsSyncStatus,
    AkuityArgocdV1ApplicationsSyncStatusDict,
)


class AkuityArgocdV1AddonHealthStatus(SdkBaseModel):
    health: Optional[AkuityArgocdV1ApplicationsHealth] = UNSET
    sync_status: Optional[AkuityArgocdV1ApplicationsSyncStatus] = Field(default=UNSET, alias="syncStatus")


class AkuityArgocdV1AddonHealthStatusDict(TypedDict):
    health: NotRequired[AkuityArgocdV1ApplicationsHealthDict]
    sync_status: NotRequired[AkuityArgocdV1ApplicationsSyncStatusDict]
