from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace_member import (
    AkuityOrganizationV1WorkspaceMember,
    AkuityOrganizationV1WorkspaceMemberDict,
)


class AkuityOrganizationV1UpdateWorkspaceMembersResponse(SdkBaseModel):
    workspace_members: Optional[list[AkuityOrganizationV1WorkspaceMember]] = Field(
        default=UNSET, alias="workspaceMembers"
    )


class AkuityOrganizationV1UpdateWorkspaceMembersResponseDict(TypedDict):
    workspace_members: NotRequired[list[AkuityOrganizationV1WorkspaceMemberDict]]
