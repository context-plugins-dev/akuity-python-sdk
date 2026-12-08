from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace import AkuityOrganizationV1Workspace, AkuityOrganizationV1WorkspaceDict


class AkuityOrganizationV1ListWorkspacesResponse(SdkBaseModel):
    workspaces: Optional[list[AkuityOrganizationV1Workspace]] = UNSET


class AkuityOrganizationV1ListWorkspacesResponseDict(TypedDict):
    workspaces: NotRequired[list[AkuityOrganizationV1WorkspaceDict]]
