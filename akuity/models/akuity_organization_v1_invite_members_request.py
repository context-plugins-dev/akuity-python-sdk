from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_invite_members_info import (
    AkuityOrganizationV1InviteMembersInfo,
    AkuityOrganizationV1InviteMembersInfoDict,
)


class AkuityOrganizationV1InviteMembersRequest(SdkBaseModel):
    emails: Optional[list[str]] = UNSET
    id: Optional[str] = UNSET
    info: Optional[AkuityOrganizationV1InviteMembersInfo] = UNSET
    role: Optional[str] = UNSET


class AkuityOrganizationV1InviteMembersRequestDict(TypedDict):
    emails: NotRequired[list[str]]
    id: NotRequired[str]
    info: NotRequired[AkuityOrganizationV1InviteMembersInfoDict]
    role: NotRequired[str]
