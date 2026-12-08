from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1GetClusterApiServerCaDataResponse(SdkBaseModel):
    data: Optional[str] = UNSET


class AkuityArgocdV1GetClusterApiServerCaDataResponseDict(TypedDict):
    data: NotRequired[str]
