from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoIpAllowListEntry(SdkBaseModel):
    description: Optional[str] = UNSET
    ip: Optional[str] = UNSET


class AkuityKargoV1KargoIpAllowListEntryDict(TypedDict):
    description: NotRequired[str]
    ip: NotRequired[str]
