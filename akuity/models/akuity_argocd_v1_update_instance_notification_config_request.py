from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityArgocdV1UpdateInstanceNotificationConfigRequest(SdkBaseModel):
    config: Optional[dict[str, str]] = UNSET
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceNotificationConfigRequestDict(TypedDict):
    config: NotRequired[dict[str, str]]
    id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
