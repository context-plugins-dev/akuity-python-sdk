from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequest(SdkBaseModel):
    config: Optional[dict[str, str]] = UNSET
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    version: Optional[str] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceImageUpdaterConfigRequestDict(TypedDict):
    config: NotRequired[dict[str, str]]
    id: NotRequired[str]
    organization_id: NotRequired[str]
    version: NotRequired[str]
    workspace_id: NotRequired[str]
