from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_addon_marketplace_install_overrides import (
    AkuityArgocdV1AddonMarketplaceInstallOverrides,
    AkuityArgocdV1AddonMarketplaceInstallOverridesDict,
)
from .akuity_argocd_v1_helm_chart_install_config import (
    AkuityArgocdV1HelmChartInstallConfig,
    AkuityArgocdV1HelmChartInstallConfigDict,
)


class AkuityArgocdV1AddonMarketplaceInstallConfig(SdkBaseModel):
    addon_name: Optional[str] = Field(default=UNSET, alias="addonName")
    helm_chart_config: Optional[AkuityArgocdV1HelmChartInstallConfig] = Field(default=UNSET, alias="helmChartConfig")
    overrides: Optional[AkuityArgocdV1AddonMarketplaceInstallOverrides] = UNSET
    repo_url: Optional[str] = Field(default=UNSET, alias="repoUrl")
    revision: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class AkuityArgocdV1AddonMarketplaceInstallConfigDict(TypedDict):
    addon_name: NotRequired[str]
    helm_chart_config: NotRequired[AkuityArgocdV1HelmChartInstallConfigDict]
    overrides: NotRequired[AkuityArgocdV1AddonMarketplaceInstallOverridesDict]
    repo_url: NotRequired[str]
    revision: NotRequired[str]
    type_: NotRequired[str]
