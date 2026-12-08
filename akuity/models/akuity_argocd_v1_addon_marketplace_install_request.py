from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install_config import (
    AkuityArgocdV1AddonMarketplaceInstallConfig,
    AkuityArgocdV1AddonMarketplaceInstallConfigDict,
)


class AkuityArgocdV1AddonMarketplaceInstallRequest(SdkBaseModel):
    config: Optional[AkuityArgocdV1AddonMarketplaceInstallConfig] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1AddonMarketplaceInstallRequestDict(TypedDict):
    config: NotRequired[AkuityArgocdV1AddonMarketplaceInstallConfigDict]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
