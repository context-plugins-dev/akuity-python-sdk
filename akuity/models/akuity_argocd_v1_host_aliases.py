from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1HostAliases(SdkBaseModel):
    hostnames: Optional[list[str]] = UNSET
    ip: Optional[str] = UNSET


class AkuityArgocdV1HostAliasesDict(TypedDict):
    hostnames: NotRequired[list[str]]
    ip: NotRequired[str]
