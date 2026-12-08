from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_user_team import AkuityOrganizationV1UserTeam, AkuityOrganizationV1UserTeamDict


class AkuityOrganizationV1GetTeamResponse(SdkBaseModel):
    user_team: Optional[AkuityOrganizationV1UserTeam] = Field(default=UNSET, alias="userTeam")


class AkuityOrganizationV1GetTeamResponseDict(TypedDict):
    user_team: NotRequired[AkuityOrganizationV1UserTeamDict]
