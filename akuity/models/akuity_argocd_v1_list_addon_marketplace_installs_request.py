from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install_filter import (
    AkuityArgocdV1AddonMarketplaceInstallFilter,
    AkuityArgocdV1AddonMarketplaceInstallFilterDict,
)


class AkuityArgocdV1ListAddonMarketplaceInstallsRequest(SdkBaseModel):
    filter: Optional[AkuityArgocdV1AddonMarketplaceInstallFilter] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")


class AkuityArgocdV1ListAddonMarketplaceInstallsRequestDict(TypedDict):
    filter: NotRequired[AkuityArgocdV1AddonMarketplaceInstallFilterDict]
    instance_id: NotRequired[str]
    limit: NotRequired[int]
    offset: NotRequired[int]
    organization_id: NotRequired[str]
    workspace_id: NotRequired[str]
