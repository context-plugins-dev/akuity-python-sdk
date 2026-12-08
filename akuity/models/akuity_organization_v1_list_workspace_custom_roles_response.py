from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_custom_role import AkuityOrganizationV1CustomRole, AkuityOrganizationV1CustomRoleDict


class AkuityOrganizationV1ListWorkspaceCustomRolesResponse(SdkBaseModel):
    custom_roles: Optional[list[AkuityOrganizationV1CustomRole]] = Field(default=UNSET, alias="customRoles")
    total_count: Optional[str] = Field(default=UNSET, alias="totalCount")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityOrganizationV1ListWorkspaceCustomRolesResponseDict(TypedDict):
    custom_roles: NotRequired[list[AkuityOrganizationV1CustomRoleDict]]
    total_count: NotRequired[str]
    workspace_id: NotRequired[str]
