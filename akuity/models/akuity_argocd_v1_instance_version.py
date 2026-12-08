from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1InstanceVersion(SdkBaseModel):
    label: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityArgocdV1InstanceVersionDict(TypedDict):
    label: NotRequired[str]
    version: NotRequired[str]
