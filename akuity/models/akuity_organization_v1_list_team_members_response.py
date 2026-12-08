from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_team_member import AkuityOrganizationV1TeamMember, AkuityOrganizationV1TeamMemberDict


class AkuityOrganizationV1ListTeamMembersResponse(SdkBaseModel):
    count: Optional[str] = UNSET
    team_members: Optional[list[AkuityOrganizationV1TeamMember]] = Field(default=UNSET, alias="teamMembers")


class AkuityOrganizationV1ListTeamMembersResponseDict(TypedDict):
    count: NotRequired[str]
    team_members: NotRequired[list[AkuityOrganizationV1TeamMemberDict]]
