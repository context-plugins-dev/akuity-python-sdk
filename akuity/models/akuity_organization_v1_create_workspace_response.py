from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_organization_v1_workspace import AkuityOrganizationV1Workspace, AkuityOrganizationV1WorkspaceDict


class AkuityOrganizationV1CreateWorkspaceResponse(SdkBaseModel):
    workspace: Optional[AkuityOrganizationV1Workspace] = UNSET


class AkuityOrganizationV1CreateWorkspaceResponseDict(TypedDict):
    workspace: NotRequired[AkuityOrganizationV1WorkspaceDict]
