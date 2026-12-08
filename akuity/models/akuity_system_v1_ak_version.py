from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuitySystemV1AkVersion(SdkBaseModel):
    features: Optional[list[str]] = UNSET
    version: Optional[str] = UNSET


class AkuitySystemV1AkVersionDict(TypedDict):
    features: NotRequired[list[str]]
    version: NotRequired[str]
