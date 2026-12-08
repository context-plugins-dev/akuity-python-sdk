from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install import (
    AkuityArgocdV1AddonMarketplaceInstall,
    AkuityArgocdV1AddonMarketplaceInstallDict,
)


class AkuityArgocdV1UpdateAddonMarketplaceInstallResponse(SdkBaseModel):
    addon_install: Optional[AkuityArgocdV1AddonMarketplaceInstall] = Field(default=UNSET, alias="addonInstall")


class AkuityArgocdV1UpdateAddonMarketplaceInstallResponseDict(TypedDict):
    addon_install: NotRequired[AkuityArgocdV1AddonMarketplaceInstallDict]
