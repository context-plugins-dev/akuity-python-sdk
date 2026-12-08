from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_organization_v1_workspace_argo_cd_instance import (
    AkuityOrganizationV1WorkspaceArgoCdInstance,
    AkuityOrganizationV1WorkspaceArgoCdInstanceDict,
)
from .akuity_organization_v1_workspace_kargo_instance import (
    AkuityOrganizationV1WorkspaceKargoInstance,
    AkuityOrganizationV1WorkspaceKargoInstanceDict,
)


class AkuityOrganizationV1Workspace(SdkBaseModel):
    argocd_instances: Optional[list[AkuityOrganizationV1WorkspaceArgoCdInstance]] = Field(
        default=UNSET, alias="argocdInstances"
    )
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    description: Optional[str] = UNSET
    id: Optional[str] = UNSET
    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    kargo_instances: Optional[list[AkuityOrganizationV1WorkspaceKargoInstance]] = Field(
        default=UNSET, alias="kargoInstances"
    )
    name: Optional[str] = UNSET
    team_member_count: Optional[int] = Field(default=UNSET, alias="teamMemberCount")
    user_member_count: Optional[int] = Field(default=UNSET, alias="userMemberCount")


class AkuityOrganizationV1WorkspaceDict(TypedDict):
    argocd_instances: NotRequired[list[AkuityOrganizationV1WorkspaceArgoCdInstanceDict]]
    create_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    is_default: NotRequired[bool]
    kargo_instances: NotRequired[list[AkuityOrganizationV1WorkspaceKargoInstanceDict]]
    name: NotRequired[str]
    team_member_count: NotRequired[int]
    user_member_count: NotRequired[int]
