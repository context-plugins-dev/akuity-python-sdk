from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1AddTeamMemberRequest(SdkBaseModel):
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    team_name: Optional[str] = Field(default=UNSET, alias="teamName")
    user_id: Optional[str] = Field(default=UNSET, alias="userId")


class AkuityOrganizationV1AddTeamMemberRequestDict(TypedDict):
    organization_id: NotRequired[str]
    team_name: NotRequired[str]
    user_id: NotRequired[str]
