from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_workspace_member_role import AkuityOrganizationV1WorkspaceMemberRoleOrStr


class AkuityOrganizationV1UpdateWorkspaceMemberRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    role: Optional[AkuityOrganizationV1WorkspaceMemberRoleOrStr] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1UpdateWorkspaceMemberRequestDict(TypedDict):
    id: NotRequired[str]
    organization_id: NotRequired[str]
    role: NotRequired[AkuityOrganizationV1WorkspaceMemberRoleOrStr]
    workspace_id: NotRequired[str]
