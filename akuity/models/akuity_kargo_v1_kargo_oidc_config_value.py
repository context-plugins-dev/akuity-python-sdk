from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoOidcConfigValue(SdkBaseModel):
    value: Optional[str] = UNSET


class AkuityKargoV1KargoOidcConfigValueDict(TypedDict):
    value: NotRequired[str]
