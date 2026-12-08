from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UserMfaStatus(SdkBaseModel):
    email: Optional[str] = UNSET
    enabled: Optional[bool] = UNSET
    role: Optional[str] = UNSET


class AkuityOrganizationV1UserMfaStatusDict(TypedDict):
    email: NotRequired[str]
    enabled: NotRequired[bool]
    role: NotRequired[str]
