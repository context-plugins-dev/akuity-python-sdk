from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_system_v1_banner import AkuitySystemV1Banner, AkuitySystemV1BannerDict


class AkuitySystemV1GetAnnouncementResponse(SdkBaseModel):
    banner: Optional[AkuitySystemV1Banner] = UNSET


class AkuitySystemV1GetAnnouncementResponseDict(TypedDict):
    banner: NotRequired[AkuitySystemV1BannerDict]
