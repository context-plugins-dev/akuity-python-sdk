from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1GetAgentVersionResponse(SdkBaseModel):
    version: Optional[str] = UNSET


class AkuitySystemV1GetAgentVersionResponseDict(TypedDict):
    version: NotRequired[str]
