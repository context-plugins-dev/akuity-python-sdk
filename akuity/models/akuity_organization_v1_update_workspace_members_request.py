from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace_member_ref import (
    AkuityOrganizationV1WorkspaceMemberRef,
    AkuityOrganizationV1WorkspaceMemberRefDict,
)


class AkuityOrganizationV1UpdateWorkspaceMembersRequest(SdkBaseModel):
    member_refs: Optional[list[AkuityOrganizationV1WorkspaceMemberRef]] = Field(default=UNSET, alias="memberRefs")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1UpdateWorkspaceMembersRequestDict(TypedDict):
    member_refs: NotRequired[list[AkuityOrganizationV1WorkspaceMemberRefDict]]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
