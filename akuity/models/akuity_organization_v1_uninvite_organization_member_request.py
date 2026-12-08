from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1UninviteOrganizationMemberRequest(SdkBaseModel):
    email: Optional[str] = UNSET
    id: Optional[str] = UNSET


class AkuityOrganizationV1UninviteOrganizationMemberRequestDict(TypedDict):
    email: NotRequired[str]
    id: NotRequired[str]
