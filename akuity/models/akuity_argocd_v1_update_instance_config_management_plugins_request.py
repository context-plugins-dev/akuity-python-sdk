from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_config_management_plugin import (
    AkuityArgocdV1ConfigManagementPlugin,
    AkuityArgocdV1ConfigManagementPluginDict,
)


class AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    plugins: Optional[list[AkuityArgocdV1ConfigManagementPlugin]] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceConfigManagementPluginsRequestDict(TypedDict):
    id: NotRequired[str]
    organization_id: NotRequired[str]
    plugins: NotRequired[list[AkuityArgocdV1ConfigManagementPluginDict]]
    workspace_id: NotRequired[str]
