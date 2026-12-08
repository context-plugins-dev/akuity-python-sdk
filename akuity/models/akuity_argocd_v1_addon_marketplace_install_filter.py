from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_chart_dependency import AkuityArgocdV1ChartDependency, AkuityArgocdV1ChartDependencyDict


class AkuityArgocdV1AddonMarketplaceInstallFilter(SdkBaseModel):
    addon_name: Optional[str] = Field(default=UNSET, alias="addonName")
    chart_dep_or_relation: Optional[bool] = Field(default=UNSET, alias="chartDepOrRelation")
    dependency: Optional[list[AkuityArgocdV1ChartDependency]] = UNSET
    id: Optional[str] = UNSET
    repo_url: Optional[str] = Field(default=UNSET, alias="repoUrl")
    revision: Optional[str] = UNSET


class AkuityArgocdV1AddonMarketplaceInstallFilterDict(TypedDict):
    addon_name: NotRequired[str]
    chart_dep_or_relation: NotRequired[bool]
    dependency: NotRequired[list[AkuityArgocdV1ChartDependencyDict]]
    id: NotRequired[str]
    repo_url: NotRequired[str]
    revision: NotRequired[str]
