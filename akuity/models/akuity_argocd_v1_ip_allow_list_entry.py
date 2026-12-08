from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1IpAllowListEntry(SdkBaseModel):
    description: Optional[str] = UNSET
    ip: Optional[str] = UNSET


class AkuityArgocdV1IpAllowListEntryDict(TypedDict):
    description: NotRequired[str]
    ip: NotRequired[str]
