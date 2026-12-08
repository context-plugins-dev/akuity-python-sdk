from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityKargoV1UpdateKargoInstanceWorkspaceRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    new_workspace_id: Optional[str] = Field(default=UNSET, alias="newWorkspaceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict(TypedDict):
    id: NotRequired[str]
    new_workspace_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
