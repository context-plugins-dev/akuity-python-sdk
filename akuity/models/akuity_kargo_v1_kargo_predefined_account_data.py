from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_kargo_v1_kargo_predefined_account_claim_value import (
    AkuityKargoV1KargoPredefinedAccountClaimValue,
    AkuityKargoV1KargoPredefinedAccountClaimValueDict,
)


class AkuityKargoV1KargoPredefinedAccountData(SdkBaseModel):
    claims: Optional[dict[str, AkuityKargoV1KargoPredefinedAccountClaimValue]] = UNSET
    email: Optional[list[str]] = UNSET
    groups: Optional[list[str]] = UNSET
    sub: Optional[list[str]] = UNSET


class AkuityKargoV1KargoPredefinedAccountDataDict(TypedDict):
    claims: NotRequired[dict[str, AkuityKargoV1KargoPredefinedAccountClaimValueDict]]
    email: NotRequired[list[str]]
    groups: NotRequired[list[str]]
    sub: NotRequired[list[str]]
