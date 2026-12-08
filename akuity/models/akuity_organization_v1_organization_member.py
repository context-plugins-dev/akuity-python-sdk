from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1OrganizationMember(SdkBaseModel):
    email: Optional[str] = UNSET
    id: Optional[str] = UNSET
    role: Optional[str] = UNSET


class AkuityOrganizationV1OrganizationMemberDict(TypedDict):
    email: NotRequired[str]
    id: NotRequired[str]
    role: NotRequired[str]
