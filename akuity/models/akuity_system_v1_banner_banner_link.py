from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1BannerBannerLink(SdkBaseModel):
    name: Optional[str] = UNSET
    url: Optional[str] = UNSET


class AkuitySystemV1BannerBannerLinkDict(TypedDict):
    name: NotRequired[str]
    url: NotRequired[str]
