from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1RegenerateInstanceAccountPasswordResponse(SdkBaseModel):
    password: Optional[str] = UNSET


class AkuityArgocdV1RegenerateInstanceAccountPasswordResponseDict(TypedDict):
    password: NotRequired[str]
