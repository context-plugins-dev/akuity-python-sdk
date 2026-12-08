from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdStatusBadgeConfig(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    url: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdStatusBadgeConfigDict(TypedDict):
    enabled: NotRequired[bool]
    url: NotRequired[str]
