from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CreateWorkspaceCustomRoleRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    policy: Optional[str] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1CreateWorkspaceCustomRoleRequestDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
    policy: NotRequired[str]
    workspace_id: NotRequired[str]
