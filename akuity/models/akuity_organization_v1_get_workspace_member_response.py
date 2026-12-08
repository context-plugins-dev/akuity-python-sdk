from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace_member import (
    AkuityOrganizationV1WorkspaceMember,
    AkuityOrganizationV1WorkspaceMemberDict,
)


class AkuityOrganizationV1GetWorkspaceMemberResponse(SdkBaseModel):
    workspace_member: Optional[AkuityOrganizationV1WorkspaceMember] = Field(default=UNSET, alias="workspaceMember")


class AkuityOrganizationV1GetWorkspaceMemberResponseDict(TypedDict):
    workspace_member: NotRequired[AkuityOrganizationV1WorkspaceMemberDict]
