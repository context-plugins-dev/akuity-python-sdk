from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1OverlayPolicy(SdkBaseModel):
    name: Optional[str] = UNSET
    policy: Optional[str] = UNSET


class AkuityArgocdV1OverlayPolicyDict(TypedDict):
    name: NotRequired[str]
    policy: NotRequired[str]
