from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1Resources(SdkBaseModel):
    cpu: Optional[str] = UNSET
    mem: Optional[str] = UNSET


class AkuityArgocdV1ResourcesDict(TypedDict):
    cpu: NotRequired[str]
    mem: NotRequired[str]
