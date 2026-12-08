from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1CreateWorkspaceRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")


class AkuityOrganizationV1CreateWorkspaceRequestDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
    organization_id: NotRequired[str]
