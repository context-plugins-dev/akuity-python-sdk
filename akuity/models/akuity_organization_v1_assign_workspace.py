from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_workspace_member_role import AkuityOrganizationV1WorkspaceMemberRoleOrStr


class AkuityOrganizationV1AssignWorkspace(SdkBaseModel):
    name: Optional[str] = UNSET
    role: Optional[AkuityOrganizationV1WorkspaceMemberRoleOrStr] = UNSET


class AkuityOrganizationV1AssignWorkspaceDict(TypedDict):
    name: NotRequired[str]
    role: NotRequired[AkuityOrganizationV1WorkspaceMemberRoleOrStr]
