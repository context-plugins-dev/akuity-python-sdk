from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_resource_customization_config import (
    AkuityArgocdV1ResourceCustomizationConfig,
    AkuityArgocdV1ResourceCustomizationConfigDict,
)


class AkuityArgocdV1UpdateInstanceResourceCustomizationsRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    ignore_resource_updates_enabled: Optional[bool] = Field(default=UNSET, alias="ignoreResourceUpdatesEnabled")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    resources: Optional[list[AkuityArgocdV1ResourceCustomizationConfig]] = UNSET
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1UpdateInstanceResourceCustomizationsRequestDict(TypedDict):
    id: NotRequired[str]
    ignore_resource_updates_enabled: NotRequired[bool]
    organization_id: NotRequired[str]
    resources: NotRequired[list[AkuityArgocdV1ResourceCustomizationConfigDict]]
    workspace_id: NotRequired[str]
