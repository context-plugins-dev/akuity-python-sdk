from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon import AkuityArgocdV1Addon, AkuityArgocdV1AddonDict


class AkuityArgocdV1RefreshInstanceAddonResponse(SdkBaseModel):
    addon: Optional[AkuityArgocdV1Addon] = UNSET


class AkuityArgocdV1RefreshInstanceAddonResponseDict(TypedDict):
    addon: NotRequired[AkuityArgocdV1AddonDict]
