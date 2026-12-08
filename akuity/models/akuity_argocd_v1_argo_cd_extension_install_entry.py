from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1ArgoCdExtensionInstallEntry(SdkBaseModel):
    id: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityArgocdV1ArgoCdExtensionInstallEntryDict(TypedDict):
    id: NotRequired[str]
    version: NotRequired[str]
