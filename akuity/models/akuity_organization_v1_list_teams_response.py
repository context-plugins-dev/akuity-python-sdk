from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_user_team import AkuityOrganizationV1UserTeam, AkuityOrganizationV1UserTeamDict


class AkuityOrganizationV1ListTeamsResponse(SdkBaseModel):
    count: Optional[str] = UNSET
    user_teams: Optional[list[AkuityOrganizationV1UserTeam]] = Field(default=UNSET, alias="userTeams")


class AkuityOrganizationV1ListTeamsResponseDict(TypedDict):
    count: NotRequired[str]
    user_teams: NotRequired[list[AkuityOrganizationV1UserTeamDict]]
