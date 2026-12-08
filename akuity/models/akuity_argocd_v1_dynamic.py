from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1Dynamic(SdkBaseModel):
    args: Optional[list[str]] = UNSET
    command: Optional[list[str]] = UNSET


class AkuityArgocdV1DynamicDict(TypedDict):
    args: NotRequired[list[str]]
    command: NotRequired[list[str]]
