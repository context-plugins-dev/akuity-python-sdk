from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_team_member import AkuityOrganizationV1TeamMember, AkuityOrganizationV1TeamMemberDict


class AkuityOrganizationV1AddTeamMemberResponse(SdkBaseModel):
    team_member: Optional[AkuityOrganizationV1TeamMember] = Field(default=UNSET, alias="teamMember")


class AkuityOrganizationV1AddTeamMemberResponseDict(TypedDict):
    team_member: NotRequired[AkuityOrganizationV1TeamMemberDict]
