from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_assign_workspace import (
    AkuityOrganizationV1AssignWorkspace,
    AkuityOrganizationV1AssignWorkspaceDict,
)


class AkuityOrganizationV1InviteMembersInfo(SdkBaseModel):
    teams: Optional[list[str]] = UNSET
    workspaces: Optional[list[AkuityOrganizationV1AssignWorkspace]] = UNSET


class AkuityOrganizationV1InviteMembersInfoDict(TypedDict):
    teams: NotRequired[list[str]]
    workspaces: NotRequired[list[AkuityOrganizationV1AssignWorkspaceDict]]
