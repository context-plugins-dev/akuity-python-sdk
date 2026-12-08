from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetInstanceCssResponse(SdkBaseModel):
    css: Optional[str] = UNSET


class AkuityArgocdV1GetInstanceCssResponseDict(TypedDict):
    css: NotRequired[str]
