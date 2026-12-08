from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace_team_member import (
    AkuityOrganizationV1WorkspaceTeamMember,
    AkuityOrganizationV1WorkspaceTeamMemberDict,
)
from .akuity_organization_v1_workspace_user_member import (
    AkuityOrganizationV1WorkspaceUserMember,
    AkuityOrganizationV1WorkspaceUserMemberDict,
)
from .enums.akuity_organization_v1_workspace_member_role import AkuityOrganizationV1WorkspaceMemberRoleOrStr


class AkuityOrganizationV1WorkspaceMember(SdkBaseModel):
    id: Optional[str] = UNSET
    role: Optional[AkuityOrganizationV1WorkspaceMemberRoleOrStr] = UNSET
    team: Optional[AkuityOrganizationV1WorkspaceTeamMember] = UNSET
    user: Optional[AkuityOrganizationV1WorkspaceUserMember] = UNSET


class AkuityOrganizationV1WorkspaceMemberDict(TypedDict):
    id: NotRequired[str]
    role: NotRequired[AkuityOrganizationV1WorkspaceMemberRoleOrStr]
    team: NotRequired[AkuityOrganizationV1WorkspaceTeamMemberDict]
    user: NotRequired[AkuityOrganizationV1WorkspaceUserMemberDict]
