from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install import (
    AkuityArgocdV1AddonMarketplaceInstall,
    AkuityArgocdV1AddonMarketplaceInstallDict,
)


class AkuityArgocdV1ListAddonMarketplaceInstallsResponse(SdkBaseModel):
    addon_installs: Optional[list[AkuityArgocdV1AddonMarketplaceInstall]] = Field(default=UNSET, alias="addonInstalls")
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class AkuityArgocdV1ListAddonMarketplaceInstallsResponseDict(TypedDict):
    addon_installs: NotRequired[list[AkuityArgocdV1AddonMarketplaceInstallDict]]
    total_count: NotRequired[int]
