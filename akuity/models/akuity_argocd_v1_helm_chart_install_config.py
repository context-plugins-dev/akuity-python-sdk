from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .akuity_argocd_v1_chart_dependency import AkuityArgocdV1ChartDependency, AkuityArgocdV1ChartDependencyDict


class AkuityArgocdV1HelmChartInstallConfig(SdkBaseModel):
    dependencies: Optional[list[AkuityArgocdV1ChartDependency]] = UNSET
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    version: Optional[str] = UNSET


class AkuityArgocdV1HelmChartInstallConfigDict(TypedDict):
    dependencies: NotRequired[list[AkuityArgocdV1ChartDependencyDict]]
    description: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
