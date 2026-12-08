from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install_config import (
    AkuityArgocdV1AddonMarketplaceInstallConfig,
    AkuityArgocdV1AddonMarketplaceInstallConfigDict,
)
from .akuity_argocd_v1_addon_marketplace_status import (
    AkuityArgocdV1AddonMarketplaceStatus,
    AkuityArgocdV1AddonMarketplaceStatusDict,
)


class AkuityArgocdV1AddonMarketplaceInstall(SdkBaseModel):
    addon_found: Optional[bool] = Field(default=UNSET, alias="addonFound")
    checksum_matched: Optional[bool] = Field(default=UNSET, alias="checksumMatched")
    config: Optional[AkuityArgocdV1AddonMarketplaceInstallConfig] = UNSET
    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteTime")
    id: Optional[str] = UNSET
    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    organization_id: Optional[str] = Field(default=UNSET, alias="organizationId")
    status_info: Optional[AkuityArgocdV1AddonMarketplaceStatus] = Field(default=UNSET, alias="statusInfo")


class AkuityArgocdV1AddonMarketplaceInstallDict(TypedDict):
    addon_found: NotRequired[bool]
    checksum_matched: NotRequired[bool]
    config: NotRequired[AkuityArgocdV1AddonMarketplaceInstallConfigDict]
    delete_time: NotRequired[RFC3339DateTime]
    id: NotRequired[str]
    instance_id: NotRequired[str]
    organization_id: NotRequired[str]
    status_info: NotRequired[AkuityArgocdV1AddonMarketplaceStatusDict]
