from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_team import AkuityOrganizationV1Team, AkuityOrganizationV1TeamDict


class AkuityOrganizationV1UserTeam(SdkBaseModel):
    custom_roles: Optional[list[str]] = Field(default=UNSET, alias="customRoles")
    is_member: Optional[bool] = Field(default=UNSET, alias="isMember")
    team: Optional[AkuityOrganizationV1Team] = UNSET


class AkuityOrganizationV1UserTeamDict(TypedDict):
    custom_roles: NotRequired[list[str]]
    is_member: NotRequired[bool]
    team: NotRequired[AkuityOrganizationV1TeamDict]
