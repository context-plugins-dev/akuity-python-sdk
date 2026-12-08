from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1KargoPredefinedAccountClaimValue(SdkBaseModel):
    values: Optional[list[str]] = UNSET


class AkuityKargoV1KargoPredefinedAccountClaimValueDict(TypedDict):
    values: NotRequired[list[str]]
