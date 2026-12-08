from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdBannerConfig(SdkBaseModel):
    message: Optional[str] = UNSET
    permanent: Optional[bool] = UNSET
    url: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdBannerConfigDict(TypedDict):
    message: NotRequired[str]
    permanent: NotRequired[bool]
    url: NotRequired[str]
