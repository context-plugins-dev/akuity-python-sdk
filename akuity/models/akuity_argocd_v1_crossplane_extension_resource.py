from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1CrossplaneExtensionResource(SdkBaseModel):
    group: Optional[str] = UNSET


class AkuityArgocdV1CrossplaneExtensionResourceDict(TypedDict):
    group: NotRequired[str]
