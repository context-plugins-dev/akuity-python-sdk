from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1Find(SdkBaseModel):
    args: Optional[list[str]] = UNSET
    command: Optional[list[str]] = UNSET
    glob: Optional[str] = UNSET


class AkuityArgocdV1FindDict(TypedDict):
    args: NotRequired[list[str]]
    command: NotRequired[list[str]]
    glob: NotRequired[str]
