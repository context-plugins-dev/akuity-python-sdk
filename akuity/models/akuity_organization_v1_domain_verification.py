from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1DomainVerification(SdkBaseModel):
    domain: Optional[str] = UNSET
    verified: Optional[bool] = UNSET


class AkuityOrganizationV1DomainVerificationDict(TypedDict):
    domain: NotRequired[str]
    verified: NotRequired[bool]
