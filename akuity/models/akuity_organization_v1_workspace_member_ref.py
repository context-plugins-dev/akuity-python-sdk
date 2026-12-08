from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_workspace_member_role import AkuityOrganizationV1WorkspaceMemberRoleOrStr


class AkuityOrganizationV1WorkspaceMemberRef(SdkBaseModel):
    role: Optional[AkuityOrganizationV1WorkspaceMemberRoleOrStr] = UNSET
    team_name: Optional[str] = Field(default=UNSET, alias="teamName")
    user_email: Optional[str] = Field(default=UNSET, alias="userEmail")
    user_id: Optional[str] = Field(default=UNSET, alias="userId")


class AkuityOrganizationV1WorkspaceMemberRefDict(TypedDict):
    role: NotRequired[AkuityOrganizationV1WorkspaceMemberRoleOrStr]
    team_name: NotRequired[str]
    user_email: NotRequired[str]
    user_id: NotRequired[str]
