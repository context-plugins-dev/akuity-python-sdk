from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceCssResponse(SdkBaseModel):
    css: Optional[str] = UNSET


class AkuityArgocdV1UpdateInstanceCssResponseDict(TypedDict):
    css: NotRequired[str]
