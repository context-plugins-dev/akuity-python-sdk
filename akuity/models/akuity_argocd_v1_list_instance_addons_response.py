from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon import AkuityArgocdV1Addon, AkuityArgocdV1AddonDict


class AkuityArgocdV1ListInstanceAddonsResponse(SdkBaseModel):
    addons: Optional[list[AkuityArgocdV1Addon]] = UNSET
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class AkuityArgocdV1ListInstanceAddonsResponseDict(TypedDict):
    addons: NotRequired[list[AkuityArgocdV1AddonDict]]
    total_count: NotRequired[int]
