from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace_member_ref import (
    AkuityOrganizationV1WorkspaceMemberRef,
    AkuityOrganizationV1WorkspaceMemberRefDict,
)


class AkuityOrganizationV1AddWorkspaceMemberRequest(SdkBaseModel):
    member_ref: Optional[AkuityOrganizationV1WorkspaceMemberRef] = Field(default=UNSET, alias="memberRef")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1AddWorkspaceMemberRequestDict(TypedDict):
    member_ref: NotRequired[AkuityOrganizationV1WorkspaceMemberRefDict]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
